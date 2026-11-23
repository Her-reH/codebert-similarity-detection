"""Evaluasi aplikasi pada folder tugas berlabel (7, 30, atau berapa pun file).

    python -m ml.evaluate_benchmark uji1
    python -m ml.evaluate_benchmark uji2 --labels uji2/labels.csv --strict

Output (reports/ml/benchmark_<folder>/):
  * pairs.csv      : prediksi CodeBERT + SVM dan ground truth per pasangan
  * metrics.json   : akurasi, precision/recall/F1 per kelas, confusion matrix
  * metrics.md     : tabel ringkas siap dikutip di Bab 4

Pembanding string matching dijalankan terpisah lewat string_matching.py.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from itertools import combinations
from pathlib import Path

from ml.benchmark import list_sources, load_pair_labels
from ml.detector import SimilarityDetector
from sklearn.metrics import f1_score

from ml.evaluator import evaluate_predictions
from ml.labels import LABEL_NAMES
from ml.linecover import common_evidence_signatures
from ml.preprocessing import read_source

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def evaluate(folder, labels_csv=None, model_path=None, output_dir=None, strict=False, templates=None):
    folder = Path(folder)
    labels_csv = Path(labels_csv) if labels_csv else folder / "labels.csv"
    files = list_sources(folder)
    sources = {path.name: read_source(path) for path in files}
    truth, defaulted = load_pair_labels(labels_csv, list(sources), strict=strict)

    from ml.submission_guard import template_signatures

    template_sources = [read_source(Path(t)) for t in (templates or [])] or None
    detector = SimilarityDetector(model_path=model_path)
    detector.load()
    common = set(common_evidence_signatures(sources.values())) | set(template_signatures(template_sources))

    rows, y_true, y_svm = [], [], []
    for name_a, name_b in combinations(sorted(sources), 2):
        result = detector.detail(sources[name_a], sources[name_b], common=common,
                                 template_sources=template_sources, batch_size=len(sources),
                                 class_sources=list(sources.values()))
        expected = truth[frozenset((name_a, name_b))]
        rows.append({
            "file_a": name_a, "file_b": name_b,
            "ground_truth": expected, "ground_truth_name": LABEL_NAMES[expected],
            "svm_label": result["label"], "svm_name": LABEL_NAMES[result["label"]],
            "svm_correct": result["label"] == expected,
            "verifikasi_menaikkan": bool(result.get("escalation_note")),
            "svm_decision_margin": result["svm_decision_margin"],
            "cosine_whitened": round(result["cosine_whitened"], 4),
            "cosine_raw": round(result["cosine_similarity"], 6),
            "supporting_score": round(result["similarity_score"], 2),
            "coverage_a": round(result["coverage_a"], 2), "coverage_b": round(result["coverage_b"], 2),
            "review_flag": result["review_flag"] or "",
        })
        y_true.append(expected)
        y_svm.append(result["label"])

    present = sorted(set(y_true))

    def scored(y_pred):
        result = evaluate_predictions(y_true, y_pred)
        # F1 macro hanya atas kelas yang benar-benar ada di ground truth; kelas
        # tanpa sampel tidak ikut dirata-rata sebagai nol.
        result["f1_macro_present_classes"] = float(
            f1_score(y_true, y_pred, labels=present, average="macro", zero_division=0))
        result["present_classes"] = present
        return result

    metrics = {
        "folder": str(folder.resolve()), "labels_csv": str(labels_csv.resolve()),
        "file_count": len(files), "pair_count": len(rows),
        "pairs_defaulted_to_tidak_mirip": defaulted,
        "model": str(detector.model_path),
        "svm": scored(y_svm),
        "note": ("Benchmark kecil bersifat indikatif, bukan estimasi generalisasi. "
                 "Gunakan bersama metrik test set dari laporan training."),
    }
    output_dir = Path(output_dir) if output_dir else PROJECT_ROOT / "reports/ml" / f"benchmark_{folder.name}"
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "pairs.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (output_dir / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False), encoding="utf-8")
    (output_dir / "metrics.md").write_text(_markdown(metrics, rows), encoding="utf-8")
    return metrics, rows, output_dir


def _markdown(metrics, rows):
    lines = [
        f"# Benchmark {Path(metrics['folder']).name}",
        "",
        f"{metrics['file_count']} file, {metrics['pair_count']} pasangan "
        f"({metrics['pairs_defaulted_to_tidak_mirip']} pasangan tanpa label dianggap Tidak Mirip).",
        "",
        "| Metode | Akurasi | F1 macro (kelas yang ada) | F1 macro (3 kelas) |",
        "|---|---|---|---|",
    ]
    m = metrics["svm"]
    lines.append(f"| CodeBERT + SVM | {m['accuracy']:.4f} | {m['f1_macro_present_classes']:.4f} "
                 f"| {m['f1_macro']:.4f} |")
    lines += ["", "Confusion matrix CodeBERT + SVM (baris aktual, kolom prediksi: Tidak Mirip, Mirip, Sangat Mirip):",
              "", "```"] + [str(r) for r in metrics["svm"]["confusion_matrix"]] + ["```", ""]
    wrong = [r for r in rows if not r["svm_correct"]]
    lines.append("Pasangan yang salah diprediksi:" if wrong else "Semua pasangan diprediksi benar.")
    for r in wrong:
        lines.append(f"- {r['file_a']} vs {r['file_b']}: aktual {r['ground_truth_name']}, prediksi {r['svm_name']}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Evaluasi aplikasi pada folder tugas berlabel.")
    parser.add_argument("folder")
    parser.add_argument("--labels", default=None, help="Default: <folder>/labels.csv")
    parser.add_argument("--model", default=None)
    parser.add_argument("--output", default=None)
    parser.add_argument("--strict", action="store_true", help="Wajibkan semua pasangan berlabel eksplisit")
    parser.add_argument("--template", nargs="*", default=None, help="File template dosen")
    args = parser.parse_args(argv)
    metrics, _rows, output_dir = evaluate(args.folder, args.labels, args.model, args.output, args.strict,
                                          args.template)
    m = metrics["svm"]
    print(f"CodeBERT + SVM : akurasi {m['accuracy']:.4f} | F1 macro (kelas yang ada) "
          f"{m['f1_macro_present_classes']:.4f}")
    print(f"Laporan: {output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
