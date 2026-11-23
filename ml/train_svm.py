"""Training model CodeBERT + SVM dengan 12 fitur pasangan.

Data latih: dataset HuggingFace (HF) + dataset LLM. Keduanya dipakai secara default.

Alur (semua acak dikunci seed 42):
  1. Muat pasangan berlabel HF dan LLM, turunkan 3 kelas (hf_levels), split group-aware
     70/15/15 sehingga satu assignment tidak muncul di dua split.
  2. Embedding CodeBERT per file (cache dipakai ulang).
  3. Tahap seleksi: whitening di-fit HANYA dari file train, GridSearchCV
     (GroupKFold=3) pada train, evaluasi validation.
  4. Tahap final: whitening di-fit ulang dari file train+validation, model
     dilatih ulang dengan hyperparameter terbaik, dievaluasi SEKALI pada test.
  4b. Pasangan negatif lintas soal (dua file dari soal berbeda, label Tidak Mirip)
     ditambahkan ke train dan validation dari file split masing-masing. Test asli
     tidak diubah; negatif lintas soal dari file test dievaluasi terpisah.
  5. Opsional: benchmark folder tugas (mis. uji1) dengan labels.csv. Benchmark
     tidak dipakai untuk memilih model atau hyperparameter.

Contoh:
    python -m ml.train_svm --overwrite                       # HF + LLM (model produksi)
    python -m ml.train_svm --hanya-hf --model-path data/models/codebert_svm_hf_saja.joblib
    python -m ml.train_svm --benchmark uji1 --overwrite      # sekaligus uji folder uji1
"""
from __future__ import annotations

import argparse
import json
import platform
import sys
import warnings
from collections import Counter
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path

import numpy as np
from sklearn.base import clone
from sklearn.model_selection import GridSearchCV, GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler, StandardScaler
from sklearn.svm import SVC

from ml.cross_negatives import DEFAULT_RATIO, LABEL_TIDAK_MIRIP, cross_assignment_negatives
from ml.codebert_encoder import ENCODER_VERSION, MODEL_NAME, CodeBERTEncoder
from ml.dataset_builder import LABEL_STRATEGY, LABEL_STRATEGY_COPY_EXTENT, derive_training_rows, derive_training_rows_copy_extent
from ml.dataset_loader import SourceResolver, load_pair_rows
from ml.dataset_splitter import group_aware_split
from ml.evaluator import evaluate_predictions
from ml.feature_engineering import (
    FEATURE_NAMES, FEATURE_VERSION, PAIR_FEATURE_NAMES, pair_metric_values,
)
from ml.labels import LABEL_NAMES
from ml.linecover import EVIDENCE_VERSION
from ml.model_manager import default_model_path, save_artifact
from ml.pair_groups import _pair_group_roots
from ml.preprocessing import PREPROCESS_VERSION, read_source
from ml.semantic_space import DEFAULT_COMPONENTS, WHITENING_VERSION, EmbeddingWhitener

SEED = 42
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PAIRS = PROJECT_ROOT / "data/dataset/Machine_Learning/huggingface/pasangan_detail.csv"
DEFAULT_SOURCE_ROOT = PROJECT_ROOT / "data/dataset/Machine_Learning/huggingface"
DEFAULT_REPORT_DIR = PROJECT_ROOT / "reports/ml/training"
LLM_ROOT = PROJECT_ROOT / "data/dataset/Machine_Learning/LLM"
# Penanda internal file dataset LLM. Nilainya dipertahankan seperti saat model
# dilatih karena ikut menentukan pembagian train/validation/test.
LLM_PREFIX = "kampus::"


def _scaled(model):
    return Pipeline([("scaler", StandardScaler()), ("model", model)])


def model_specs():
    """(nama, estimator, grid). Hanya SVM; pembanding string matching ada di string_matching.py."""
    svm_grid = {
        "scaler": [StandardScaler(), RobustScaler()],
        "model__C": [0.1, 1.0, 10.0, 100.0],
        "model__gamma": ["scale", 0.01, 0.1, 1.0],
    }
    svm = lambda: _scaled(SVC(kernel="rbf", class_weight="balanced", random_state=SEED))
    return [("SVM", svm(), svm_grid)]


def _features(rows_or_pairs, embeddings, scalars, whitener):
    output = []
    for (key_a, key_b), scalar in zip(rows_or_pairs, scalars):
        cos = whitener.cosine(embeddings[key_a], embeddings[key_b])
        output.append([cos] + list(scalar))
    return np.asarray(output, dtype=np.float32)


def _fit_whitener(file_keys, embeddings, components):
    keys = sorted(set(file_keys))
    return EmbeddingWhitener().fit(np.stack([embeddings[key] for key in keys]), components)


def _files_of(index, pairs):
    return [key for i in index for key in pairs[i]]


def _describe_params(params):
    return {key: (type(value).__name__ if hasattr(value, "fit") else value) for key, value in params.items()}


def _metric_row(args):
    text_a, text_b = args
    values = pair_metric_values(text_a, text_b)
    return [values[n] for n in PAIR_FEATURE_NAMES]


def _pair_scalars(pairs, sources, cache_file=None, workers=None):
    """Hitung metrik leksikal/baris dengan cache disk + paralel + progress.

    Cache dikunci oleh hash isi kedua file dan versi fitur, jadi training ulang
    hanya menghitung pasangan yang benar-benar baru/berubah.
    """
    import hashlib
    import os
    import time

    import joblib

    version = f"{FEATURE_VERSION}|{EVIDENCE_VERSION}|{PREPROCESS_VERSION}"
    cache = {}
    if cache_file and Path(cache_file).is_file():
        try:
            stored = joblib.load(cache_file)
            if stored.get("version") == version:
                cache = stored["rows"]
        except Exception:
            cache = {}

    def key(a, b):
        h = hashlib.sha256()
        h.update(sources[a].encode("utf-8", "replace"))
        h.update(b"\0")
        h.update(sources[b].encode("utf-8", "replace"))
        return h.hexdigest()

    keys = [key(a, b) for a, b in pairs]
    todo = [i for i, k in enumerate(keys) if k not in cache]
    total = len(pairs)
    print(f"Metrik leksikal/baris: {total - len(todo)} dari cache, {len(todo)} dihitung...", flush=True)
    if todo:
        tasks = [(sources[pairs[i][0]], sources[pairs[i][1]]) for i in todo]
        start = time.time()
        step = max(50, len(todo) // 20)
        results = None
        workers = workers or max(1, (os.cpu_count() or 2) - 1)
        if workers > 1 and len(todo) >= 100:
            try:
                from concurrent.futures import ProcessPoolExecutor
                results = []
                with ProcessPoolExecutor(max_workers=workers) as pool:
                    for done, row in enumerate(pool.map(_metric_row, tasks, chunksize=16), 1):
                        results.append(row)
                        if done % step == 0 or done == len(todo):
                            print(f"  metrik {done}/{len(todo)} ({time.time() - start:.0f} detik)", flush=True)
            except Exception as exc:  # fallback serial bila multiprocessing gagal
                print(f"  paralel gagal ({exc}); lanjut serial", flush=True)
                results = None
        if results is None:
            results = []
            for done, task in enumerate(tasks, 1):
                results.append(_metric_row(task))
                if done % step == 0 or done == len(todo):
                    print(f"  metrik {done}/{len(todo)} ({time.time() - start:.0f} detik)", flush=True)
        for i, row in zip(todo, results):
            cache[keys[i]] = row
        if cache_file:
            Path(cache_file).parent.mkdir(parents=True, exist_ok=True)
            joblib.dump({"version": version, "rows": cache}, cache_file, compress=3)
    return [list(cache[k]) for k in keys]


def load_benchmark(folder, labels_csv, encoder, strict=False):
    from ml.benchmark import list_sources, load_pair_labels

    files = list_sources(folder)
    sources = {path.name: read_source(path) for path in files}
    labels, defaulted = load_pair_labels(labels_csv, list(sources), strict=strict)
    embeddings = encoder.encode_many(sources)
    pairs = [(a, b) for a, b in combinations(sorted(sources), 2)]
    scalars = [_metric_row((sources[a], sources[b])) for a, b in pairs]
    y = np.asarray([labels[frozenset(pair)] for pair in pairs], dtype=int)
    return {"pairs": pairs, "embeddings": embeddings, "scalars": scalars, "y": y,
            "defaulted_pairs": defaulted, "folder": str(folder), "labels_csv": str(labels_csv)}


def _load_dataset(pairs_csv, derive, prefix=""):
    """Baca satu dataset pasangan; kunci file dan grup diberi awalan agar tidak bentrok."""
    rows, derivation = derive(load_pair_rows(pairs_csv))
    roots = _pair_group_roots([
        {"File_1": r["file_1"], "File_2": r["file_2"], "Group": r["group"]} for r in rows
    ])
    groups = [prefix + roots[r["file_1"].replace("\\", "/").strip("/")] for r in rows]
    for row in rows:
        row["file_1"], row["file_2"] = prefix + row["file_1"], prefix + row["file_2"]
        row["dataset"] = "llm" if prefix else "huggingface"
    return rows, groups, derivation


def train(pairs_csv=DEFAULT_PAIRS, source_root=DEFAULT_SOURCE_ROOT, model_path=None,
          report_dir=DEFAULT_REPORT_DIR, cache_dir=None, components=DEFAULT_COMPONENTS,
          benchmark=None, benchmark_labels=None, overwrite=False, label_strategy=LABEL_STRATEGY,
          llm_root: Path | str | None = LLM_ROOT, include_hf=True, cross_ratio=DEFAULT_RATIO):
    """llm_root: folder dataset LLM (berisi pasangan_detail.csv); None = tidak dipakai."""
    warnings.filterwarnings("ignore", category=UserWarning)
    derive = derive_training_rows_copy_extent if label_strategy == LABEL_STRATEGY_COPY_EXTENT else derive_training_rows
    rows, group_list, derivation = [], [], {}
    if include_hf:
        rows, group_list, derivation = _load_dataset(pairs_csv, derive)
    if llm_root:
        llm_csv = Path(llm_root) / "pasangan_detail.csv"
        if not llm_csv.is_file():
            raise FileNotFoundError(
                f"{llm_csv} belum ada. Jalankan dulu: python scripts/build_llm_dataset.py")
        l_rows, l_groups, l_derivation = _load_dataset(llm_csv, derive_training_rows, LLM_PREFIX)
        rows, group_list = rows + l_rows, group_list + l_groups
        derivation = {"huggingface": derivation, "llm": l_derivation} if include_hf else {"llm": l_derivation}
    if not rows:
        raise ValueError("Tidak ada data latih.")
    groups = np.asarray(group_list, dtype=object)
    y = np.asarray([int(r["label"]) for r in rows], dtype=int)
    dataset_of = np.asarray([r["dataset"] for r in rows], dtype=object)
    train_idx, val_idx, test_idx = group_aware_split(y, groups, seed=SEED)
    pairs = [(r["file_1"], r["file_2"]) for r in rows]
    group_list = list(groups)
    y_list, dataset_list = y.tolist(), dataset_of.tolist()
    added = {"train": [], "validation": [], "test": []}
    if cross_ratio > 0:
        known = list(pairs)
        for salt, (name, idx) in enumerate((("train", train_idx), ("validation", val_idx), ("test", test_idx)), 1):
            count = int(round(len(idx) * cross_ratio))
            new = cross_assignment_negatives(pairs, group_list, idx, count, seed=SEED + salt, existing=known)
            start = len(pairs)
            for a, b, group in new:
                pairs.append((a, b))
                group_list.append(group)
                y_list.append(LABEL_TIDAK_MIRIP)
                dataset_list.append("lintas_soal")
            known += [(a, b) for a, b, _ in new]
            added[name] = list(range(start, len(pairs)))
    train_idx = np.concatenate((train_idx, np.asarray(added["train"], dtype=int)))
    val_idx = np.concatenate((val_idx, np.asarray(added["validation"], dtype=int)))
    cross_test_idx = np.asarray(added["test"], dtype=int)
    groups = np.asarray(group_list, dtype=object)
    y = np.asarray(y_list, dtype=int)
    dataset_of = np.asarray(dataset_list, dtype=object)

    encoder = CodeBERTEncoder(cache_dir=cache_dir or PROJECT_ROOT / "data/cache/codebert")
    sources = {}
    with SourceResolver(source_root) as resolver, SourceResolver(llm_root or source_root) as l_resolver:
        for a, b in pairs:
            for key in (a, b):
                if key in sources:
                    continue
                if key.startswith(LLM_PREFIX):
                    sources[key] = l_resolver.read(key[len(LLM_PREFIX):])
                else:
                    sources[key] = resolver.read(key)
    n_hf = int((dataset_of == "huggingface").sum())
    print(f"Dataset: HF {n_hf} pasangan + LLM {len(rows) - n_hf} pasangan")
    print(f"Pasangan: {len(rows)} | file unik: {len(sources)} | split: "
          f"{len(train_idx) - len(added['train'])}/{len(val_idx) - len(added['validation'])}/{len(test_idx)}")
    if cross_ratio > 0:
        print(f"Negatif lintas soal: train +{len(added['train'])}, validation +{len(added['validation'])}, "
              f"uji terpisah {len(cross_test_idx)}")
    embeddings = encoder.encode_many(sources)
    scalars = _pair_scalars(pairs, sources, PROJECT_ROOT / "data/cache/pair_metrics.joblib")
    print("Fitur leksikal/baris selesai dihitung.")

    whitener_select = _fit_whitener(_files_of(train_idx, pairs), embeddings, components)
    final_fit_idx = np.concatenate((train_idx, val_idx))
    whitener_final = _fit_whitener(_files_of(final_fit_idx, pairs), embeddings, components)
    test_files = set(_files_of(test_idx, pairs))
    if test_files & set(_files_of(final_fit_idx, pairs)):
        print("Catatan: sebagian file muncul di split berbeda lewat assignment lain; "
              "group-split tetap dijaga di level pasangan.")

    bench = None
    if benchmark:
        labels_csv = benchmark_labels or Path(benchmark) / "labels.csv"
        bench = load_benchmark(benchmark, labels_csv, encoder)

    results, production = [], None
    for name, estimator, grid in model_specs():
        X_select = _features(pairs, embeddings, scalars, whitener_select)
        search = GridSearchCV(estimator, grid, scoring="f1_macro", cv=GroupKFold(n_splits=3),
                              n_jobs=1, refit=True)
        search.fit(X_select[train_idx], y[train_idx], groups=groups[train_idx])
        validation = evaluate_predictions(y[val_idx], search.best_estimator_.predict(X_select[val_idx]))

        X_final = _features(pairs, embeddings, scalars, whitener_final)
        final = clone(search.best_estimator_)
        final.fit(X_final[final_fit_idx], y[final_fit_idx])
        test_pred = final.predict(X_final[test_idx])
        test = evaluate_predictions(y[test_idx], test_pred)
        test_by_dataset = {}
        for dataset in sorted(set(dataset_of[test_idx])):
            mask = dataset_of[test_idx] == dataset
            if mask.sum() >= 5:
                test_by_dataset[dataset] = evaluate_predictions(y[test_idx][mask], test_pred[mask])

        cross_test = None
        if len(cross_test_idx):
            cross_pred = final.predict(X_final[cross_test_idx])
            cross_test = {
                "pairs": int(len(cross_test_idx)),
                "benar_tidak_mirip": int((cross_pred == LABEL_TIDAK_MIRIP).sum()),
                "salah_mirip": int((cross_pred == 1).sum()),
                "salah_sangat_mirip": int((cross_pred == 2).sum()),
                "accuracy": round(float((cross_pred == LABEL_TIDAK_MIRIP).mean()), 4),
            }

        entry = {
            "test_lintas_soal": cross_test,
            "model": name, "best_params": _describe_params(search.best_params_),
            "cv_f1_macro": round(float(search.best_score_), 4),
            "validation": validation, "test": test, "test_per_dataset": test_by_dataset,
        }
        if bench is not None:
            Xb = _features(bench["pairs"], bench["embeddings"], bench["scalars"], whitener_final)
            predicted = final.predict(Xb)
            entry["benchmark"] = evaluate_predictions(bench["y"], predicted)
            entry["benchmark_predictions"] = {
                f"{a}|{b}": int(p) for (a, b), p in zip(bench["pairs"], predicted)
            }
        results.append(entry)
        bench_text = f" | benchmark acc={entry['benchmark']['accuracy']:.3f}" if bench else ""
        per = "".join(f" | {d} F1={m['f1_macro']:.3f}" for d, m in test_by_dataset.items()) if len(test_by_dataset) > 1 else ""
        print(f"{name:32s} CV F1={entry['cv_f1_macro']:.3f} | val F1={validation['f1_macro']:.3f} "
              f"| test F1={test['f1_macro']:.3f} acc={test['accuracy']:.3f}{per}{bench_text}")
        if cross_test:
            print(f"{'':32s} uji lintas soal: {cross_test['benar_tidak_mirip']}/{cross_test['pairs']} benar Tidak Mirip "
                  f"(salah Mirip {cross_test['salah_mirip']}, salah Sangat Mirip {cross_test['salah_sangat_mirip']})")
        if production is None:
            production = (final, entry)

    if production is None:
        raise RuntimeError("Tidak ada model yang berhasil dilatih.")
    estimator, main_entry = production
    whitening_components = whitener_final.components
    if whitening_components is None:
        raise RuntimeError("Whitening gagal di-fit.")
    metadata = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "model_name": MODEL_NAME,
        "encoder_version": ENCODER_VERSION,
        "preprocessing_version": PREPROCESS_VERSION,
        "evidence_version": EVIDENCE_VERSION,
        "whitening": {"version": WHITENING_VERSION, "components": int(whitening_components.shape[1]),
                      "fit_on": "file train+validation saja (test tidak pernah dipakai)"},
        "classes": [0, 1, 2],
        "label_mapping": {str(k): v for k, v in LABEL_NAMES.items()},
        "label_strategy": label_strategy,
        "label_derivation": derivation,
        "classifier": "SVC RBF (class_weight=balanced) dalam Pipeline scaler",
        "best_params": main_entry["best_params"],
        "cv_f1_macro": main_entry["cv_f1_macro"],
        "validation_metrics": main_entry["validation"],
        "test_metrics": main_entry["test"],
        "split_sizes": {"train": int(len(train_idx)), "validation": int(len(val_idx)), "test": int(len(test_idx))},
        "label_distribution": {str(k): int(v) for k, v in sorted(Counter(
            y[np.concatenate((train_idx, val_idx, test_idx))].tolist()).items())},
        "datasets": {d: int((dataset_of == d).sum()) for d in sorted(set(dataset_of))},
        "cross_negatives": {"ratio": cross_ratio, "train": len(added["train"]),
                            "validation": len(added["validation"]),
                            "test_lintas_soal": main_entry.get("test_lintas_soal")},
        "random_seed": SEED,
        "python": platform.python_version(),
        "sklearn_version": __import__("sklearn").__version__,
        "decision_policy": "Kategori akhir = prediksi SVM. Bukti baris hanya memberi peringatan tinjauan manual.",
    }
    model_path = Path(model_path) if model_path else default_model_path()
    save_artifact(model_path, estimator, whitener_final, metadata, overwrite=overwrite)

    report_dir = Path(report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)
    payload = {"metadata": metadata, "comparison": results,
               "feature_names": list(FEATURE_NAMES), "feature_version": FEATURE_VERSION,
               "benchmark": None if bench is None else {
                   "folder": bench["folder"], "labels_csv": bench["labels_csv"],
                   "pairs": len(bench["pairs"]), "defaulted_to_tidak_mirip": bench["defaulted_pairs"],
                   "note": "Benchmark tidak dipakai untuk seleksi model; ukurannya kecil sehingga bersifat indikatif."}}
    (report_dir / "training_report.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    (report_dir / "comparison.md").write_text(_markdown(results, bench), encoding="utf-8")
    print(f"\nMODEL  : {model_path}\nLAPORAN: {report_dir}")
    return payload


def _markdown(results, bench):
    header = "| Model | CV F1-macro | Val F1-macro | Test akurasi | Test F1-macro |"
    line = "|---|---|---|---|---|"
    if bench:
        header += " Benchmark akurasi |"
        line += "---|"
    rows = [header, line]
    for entry in results:
        row = (f"| {entry['model']} | {entry['cv_f1_macro']:.4f} | {entry['validation']['f1_macro']:.4f} "
               f"| {entry['test']['accuracy']:.4f} | {entry['test']['f1_macro']:.4f} |")
        if bench:
            row += f" {entry['benchmark']['accuracy']:.4f} |"
        rows.append(row)
    main = results[0]
    rows += ["", "Confusion matrix test (SVM utama), baris = aktual, kolom = prediksi "
             "[Tidak Mirip, Mirip, Sangat Mirip]:", "", "```",
             "\n".join(str(r) for r in main["test"]["confusion_matrix"]), "```"]
    if bench:
        rows += ["", f"Benchmark: {bench['folder']} ({len(bench['pairs'])} pasangan, "
                 f"{bench['defaulted_pairs']} pasangan tanpa label dianggap Tidak Mirip)."]
    return "\n".join(rows) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Latih model CodeBERT + SVM.")
    parser.add_argument("--pairs", default=str(DEFAULT_PAIRS))
    parser.add_argument("--source-root", default=str(DEFAULT_SOURCE_ROOT))
    parser.add_argument("--model-path", default=None)
    parser.add_argument("--report-dir", default=str(DEFAULT_REPORT_DIR))
    parser.add_argument("--cache-dir", default=None)
    parser.add_argument("--components", type=int, default=DEFAULT_COMPONENTS)
    parser.add_argument("--benchmark", default=None, help="Folder tugas, mis. uji1")
    parser.add_argument("--benchmark-labels", default=None, help="Default: <benchmark>/labels.csv")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--label-strategy", choices=(LABEL_STRATEGY, LABEL_STRATEGY_COPY_EXTENT), default=LABEL_STRATEGY,
                        help="hf_levels (default, model produksi) atau hf_levels_copy_extent (eksperimen: + pasangan salin penuh/sebagian/tambah)")
    parser.add_argument("--llm-root", default=str(LLM_ROOT), help="Folder dataset LLM")
    parser.add_argument("--rasio-negatif", type=float, default=DEFAULT_RATIO,
                        help="Rasio pasangan negatif lintas soal per split (0 = tidak ditambah)")
    pilihan = parser.add_mutually_exclusive_group()
    pilihan.add_argument("--hanya-hf", action="store_true", help="Latih hanya dengan dataset HF")
    pilihan.add_argument("--hanya-llm", action="store_true", help="Latih hanya dengan dataset LLM")
    args = parser.parse_args(argv)
    llm_root = None if args.hanya_hf else args.llm_root
    train(args.pairs, args.source_root, args.model_path, args.report_dir, args.cache_dir,
          args.components, args.benchmark, args.benchmark_labels, args.overwrite, args.label_strategy,
          llm_root=llm_root, include_hf=not args.hanya_llm, cross_ratio=args.rasio_negatif)
    return 0


if __name__ == "__main__":
    sys.exit(main())
