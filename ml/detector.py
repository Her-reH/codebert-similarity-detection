"""Inference CodeBERT + SVM untuk kemiripan source code berpasangan.

Kebijakan keputusan:
  * Kategori utama = prediksi SVM pada 12 fitur pasangan
    (cosine CodeBERT ter-whitening + 11 metrik leksikal/baris).
  * Kiriman divalidasi dulu (kosong/biner/terlalu besar dilewati dengan alasan).
  * Kode template dosen dan kode yang dipakai mayoritas kelas (>= 4 kiriman)
    dikeluarkan sebelum fitur dihitung, sehingga kerangka bersama tidak dianggap bukti.
  * Jaring pengaman: bila SVM memprediksi Tidak Mirip tetapi (a) LCS dan cakupan
    baris melampaui ambang terkalibrasi, atau (b) pasangan memakai banyak literal
    khas yang tidak dipakai kiriman lain dengan urutan langkah serupa, kategori
    dinaikkan ke Mirip dan alasannya disimpan. Bila kedua file klon tipe 1/2 (struktur token
    identik setelah identifier, string, dan angka diabstraksi), Mirip dinaikkan ke Sangat Mirip.
    Label tidak pernah diturunkan; prediksi SVM asli tetap
    dilaporkan (raw_svm_label).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from ml.codebert_encoder import CodeBERTEncoder
from ml.feature_engineering import FEATURE_NAMES, pair_features
from ml.labels import (
    band_review_note, clone_escalation, evidence_review_flag, label_name, literal_escalation, structural_escalation,
    validate_label,
)
from ml.literal_evidence import LiteralContext
from ml.linecover import EVIDENCE_VERSION, common_evidence_signatures, matched_line_groups
from ml.model_manager import default_model_path, load_artifact
from ml.submission_guard import (
    WHOLE_CLASS_NOTE, SubmissionIssue, apply_corpus_filter, check_source, template_signatures,
)
from ml.similarity import (
    combined_similarity_score,
    cosine_similarity,
    display_similarity_metrics,
    transformation_metrics,
)

CLASSIFICATION_METHOD = "svm_whitened_codebert"


class SimilarityDetector:
    def __init__(self, model_path=None, encoder=None, cache_dir=None):
        project_root = Path(__file__).resolve().parents[1]
        self._model_path = Path(model_path) if model_path else default_model_path()
        self.encoder = encoder or CodeBERTEncoder(
            cache_dir=cache_dir or project_root / "data" / "cache" / "codebert"
        )
        self._estimator = None
        self._whitener = None
        self._metadata = None
        # Konteks korpus batch terakhir, dipakai ulang oleh detail() untuk highlight.
        self._last_common_signatures = None
        self._last_template_signatures = frozenset()
        self._last_corpus = (set(), 0)
        self._last_literals = None
        self.last_skipped = []   # [(id, kode_alasan, pesan)] dari compare() terakhir

    @classmethod
    def from_components(cls, estimator, whitener, encoder, metadata=None):
        """Bangun detector dari komponen yang sudah ada (dipakai test)."""
        detector = cls.__new__(cls)
        detector._model_path = None
        detector.encoder = encoder
        detector._estimator = estimator
        detector._whitener = whitener
        detector._metadata = metadata or {}
        detector._last_common_signatures = None
        detector._last_template_signatures = frozenset()
        detector._last_corpus = (set(), 0)
        detector._last_literals = None
        detector.last_skipped = []
        return detector

    @property
    def model_path(self):
        return self._model_path

    def load(self):
        if self._estimator is None:
            estimator, whitener, metadata = load_artifact(self._model_path)
            if whitener.mean is None or self.encoder.embedding_dimension != whitener.mean.shape[0]:
                raise ValueError("Dimensi embedding encoder tidak cocok dengan artifact.")
            self._estimator, self._whitener, self._metadata = estimator, whitener, metadata
        return self._estimator, self._whitener, self._metadata

    # ------------------------------------------------------------------
    def _decision_margin(self, features):
        """Selisih skor keputusan kelas teratas vs kedua (bukan probabilitas)."""
        estimator = self._estimator
        if estimator is None or not hasattr(estimator, "decision_function"):
            return None
        try:
            values = np.asarray(estimator.decision_function(features)).reshape(-1)
        except Exception:
            return None
        if values.size < 2:
            return None
        ordered = np.sort(values)[::-1]
        return float(ordered[0] - ordered[1])

    def _analyze(self, emb_a, emb_b, checked_a, checked_b, common, literals=None):
        """checked_*: CheckedSource. Model memakai teks tanpa template; bukti memakai teks asli."""
        estimator, whitener, _metadata = self.load()
        features = pair_features(
            emb_a, emb_b, checked_a.analysis_text, checked_b.analysis_text, whitener
        ).reshape(1, -1)
        source_a, source_b = checked_a.text, checked_b.text
        svm_label = validate_label(estimator.predict(features)[0])

        evidence = matched_line_groups(source_a, source_b, common)
        coverage_a, coverage_b = float(evidence["coverage_a"]), float(evidence["coverage_b"])
        line_lcs = float(features[0, FEATURE_NAMES.index("line_lcs_similarity")])
        label, escalation_note = structural_escalation(
            svm_label, line_lcs, coverage_a, coverage_b, checked_a.statements, checked_b.statements
        )
        if escalation_note is None and literals is not None:
            count, jaccard, examples = literals.shared(checked_a.analysis_text, checked_b.analysis_text)
            label, escalation_note = literal_escalation(
                svm_label, count, jaccard, line_lcs, literals.size, examples
            )
        label, clone_note = clone_escalation(label, checked_a.analysis_text, checked_b.analysis_text)
        if clone_note:
            escalation_note = f"{escalation_note} {clone_note}" if escalation_note else clone_note
        score_metrics = display_similarity_metrics(source_a, source_b, common)
        raw_cosine = cosine_similarity(emb_a, emb_b)
        score, components = combined_similarity_score(
            score_metrics, (coverage_a + coverage_b) / 2.0, raw_cosine
        )
        review_flag = (WHOLE_CLASS_NOTE if (checked_a.whole_class or checked_b.whole_class)
                       else escalation_note
                       or evidence_review_flag(label, coverage_a, coverage_b,
                                               short=checked_a.short or checked_b.short))
        band_note = band_review_note(label, score)
        if band_note:
            review_flag = f"{review_flag} {band_note}" if review_flag else band_note
        return {
            "label": label,
            "features": features[0],
            "evidence": evidence,
            "score": score,
            "score_components": components,
            "score_metrics": score_metrics,
            "cosine_raw": raw_cosine,
            "cosine_whitened": float(features[0, 0]),
            "margin": self._decision_margin(features),
            "svm_label": svm_label,
            "escalation_note": escalation_note,
            "review_flag": review_flag,
            "band_note": band_note,
            "notes": checked_a.notes + checked_b.notes,
        }

    def _class_context(self, class_sources, template_sigs):
        """Konteks kelas (kode umum, ukuran, literal langka), di-cache per isi kelas.

        Tanpa cache, laporan per pasangan menghitung ulang konteks yang sama
        n(n-1)/2 kali.
        """
        key = (hash(class_sources), template_sigs)
        cache = self.__dict__.setdefault("_class_cache", {})
        if key not in cache:
            class_checked = []
            for text in class_sources:
                try:
                    class_checked.append(check_source(text, template_sigs))
                except SubmissionIssue:
                    continue
            common = set(common_evidence_signatures(item.text for item in class_checked))
            batch_size = len(class_checked)
            filtered = [apply_corpus_filter(item, common, batch_size) for item in class_checked]
            cache.clear()  # cukup simpan satu kelas terakhir
            cache[key] = (common, batch_size, LiteralContext(item.analysis_text for item in filtered))
        common, batch_size, literals = cache[key]
        return set(common), batch_size, literals

    # ------------------------------------------------------------------
    def compare(self, items, progress=None, template_sources=None):
        """Bandingkan semua pasangan. Kiriman yang tidak dapat dinilai dilewati.

        Alasan kiriman yang dilewati tersedia di ``self.last_skipped``.
        """
        if len(items) < 2:
            raise ValueError("Minimal dua source code diperlukan untuk dibandingkan.")
        self.load()
        template_sigs = template_signatures(template_sources)
        self._last_template_signatures = template_sigs
        self.last_skipped = []
        valid = []
        for submission_id, source in items:
            try:
                valid.append((submission_id, check_source(source, template_sigs)))
            except SubmissionIssue as issue:
                self.last_skipped.append((submission_id, issue.code, str(issue)))
        corpus = common_evidence_signatures(item.text for _id, item in valid)
        prepared = []
        for index, (submission_id, checked) in enumerate(valid, start=1):
            checked = apply_corpus_filter(checked, corpus, len(valid))
            try:
                embedding = self.encoder.encode(checked.analysis_text)
            except ValueError as error:  # mis. preprocessing tidak menghasilkan token
                self.last_skipped.append((submission_id, "tanpa_kode", str(error)))
            else:
                prepared.append((submission_id, checked, embedding))
            if progress:
                progress(int(index / max(1, len(valid)) * 20),
                         f"Membaca dan membuat embedding {index}/{len(valid)}")
        if len(prepared) < 2:
            reasons = "; ".join(f"{sid}: {msg}" for sid, _code, msg in self.last_skipped)
            raise ValueError(
                "Kurang dari 2 kiriman yang dapat dinilai. " + (reasons or "")
            )

        common = set(corpus) | set(template_sigs)
        self._last_common_signatures = common
        self._last_corpus = (set(corpus), len(valid))
        literals = LiteralContext(item.analysis_text for _id, item, _emb in prepared)
        self._last_literals = literals

        total = len(prepared) * (len(prepared) - 1) // 2
        results, completed = [], 0
        for index_a in range(len(prepared)):
            id_a, checked_a, emb_a = prepared[index_a]
            for index_b in range(index_a + 1, len(prepared)):
                id_b, checked_b, emb_b = prepared[index_b]
                analysis = self._analyze(emb_a, emb_b, checked_a, checked_b, common, literals)
                # (id_a, id_b, nilai kemiripan, kategori akhir, cosine ter-whitening,
                #  catatan bila kategori tidak sesuai rentang 30/80)
                results.append((id_a, id_b, analysis["score"], analysis["label"],
                                analysis["cosine_whitened"], analysis["band_note"]))
                completed += 1
                if progress:
                    progress(20 + int(completed / total * 80),
                             f"Mengklasifikasikan pasangan {completed}/{total}")
        return results

    def detail(self, code_a, code_b, common=None, template_sources=None, batch_size=None,
               class_sources=None):
        """Analisis satu pasangan. Melempar SubmissionIssue bila kiriman tidak dapat dinilai.

        common     : signature kode umum kelas (None = pakai konteks compare() terakhir).
        batch_size : jumlah kiriman di kelas asal ``common``; bila >= 4, kode umum
                     juga dikeluarkan dari fitur model (sama seperti compare()).
        """
        template_sigs = (template_signatures(template_sources) if template_sources is not None
                         else self._last_template_signatures)
        literals = None
        if class_sources is not None:
            common, batch_size, literals = self._class_context(tuple(class_sources), template_sigs)
        use_last = common is None
        if use_last:
            common = self._last_common_signatures
        if batch_size is not None:
            corpus = set(common or ())
        elif use_last:
            corpus, batch_size = getattr(self, "_last_corpus", (set(), 0))
            literals = getattr(self, "_last_literals", None)
        else:
            corpus, batch_size = set(), 0  # konteks eksplisit tanpa ukuran kelas
        if template_sigs:
            common = set(common or ()) | set(template_sigs)
        checked_a = check_source(code_a, template_sigs)
        checked_b = check_source(code_b, template_sigs)
        checked_a = apply_corpus_filter(checked_a, corpus, batch_size)
        checked_b = apply_corpus_filter(checked_b, corpus, batch_size)
        emb_a = self.encoder.encode(checked_a.analysis_text)
        emb_b = self.encoder.encode(checked_b.analysis_text)
        analysis = self._analyze(emb_a, emb_b, checked_a, checked_b, common, literals)
        code_a, code_b = checked_a.text, checked_b.text
        label = analysis["label"]
        feature_map = {
            name: float(value) for name, value in zip(FEATURE_NAMES, analysis["features"])
        }
        return {
            **analysis["evidence"],
            # Kategori akhir = prediksi SVM.
            "kategori": label,
            "label": label,
            "label_name": label_name(label),
            "svm_label": label,
            "raw_svm_label": analysis["svm_label"],
            "raw_svm_label_name": label_name(analysis["svm_label"]),
            "classifier_prediction": analysis["svm_label"],
            "svm_raw_prediction": analysis["svm_label"],
            "classification_method": CLASSIFICATION_METHOD,
            "classification_reason": ("structural_escalation" if analysis["escalation_note"]
                                      else "svm_prediction"),
            "escalation_note": analysis["escalation_note"],
            "svm_decision_margin": analysis["margin"],
            "svm_probability": None,
            "review_flag": analysis["review_flag"],
            "notes": analysis["notes"],
            "short_submission": checked_a.short or checked_b.short,
            "template_applied": bool(template_sigs),
            # Metrik pendukung (bukan penentu kategori).
            "similarity_score": analysis["score"],
            "similarity_percent": analysis["score"],
            "score_method": (
                "corpus_filtered_statement_evidence" if common
                else "pair_only_statement_evidence"
            ),
            "score_is_corpus_independent": not bool(common),
            "common_line_filter_applied": bool(common),
            "evidence_version": EVIDENCE_VERSION,
            "cosine_similarity": analysis["cosine_raw"],
            "cosine_whitened": analysis["cosine_whitened"],
            "pair_feature_metrics": feature_map,
            "lexical_metrics": tuple(feature_map[name] for name in (
                "shingle_jaccard", "token_containment", "sequence_similarity", "token_length_ratio")),
            "score_metrics": analysis["score_metrics"],
            "score_lexical_metrics": analysis["score_metrics"],
            "score_components": analysis["score_components"],
            "transformation_metrics": transformation_metrics(code_a, code_b),
        }
