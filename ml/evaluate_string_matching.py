"""Bandingkan string matching dengan CodeBERT + SVM pada data uji yang sama.

Data uji dibentuk ulang dengan langkah dan seed yang sama seperti ml.train_svm,
sehingga 633 pasangan test dan 158 pasangan uji lintas soal identik dengan yang
dipakai saat pelatihan. String matching (string_matching/string_matching.py)
dijalankan pada pasangan itu, lalu hasilnya diletakkan berdampingan dengan
metrik CodeBERT + SVM dari reports/ml/training/training_report.json.

Pemakaian:
    py -m ml.evaluate_string_matching
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

from ml.cross_negatives import DEFAULT_RATIO, LABEL_TIDAK_MIRIP, cross_assignment_negatives
from ml.dataset_builder import derive_training_rows
from ml.dataset_loader import SourceResolver
from ml.dataset_splitter import group_aware_split
from ml.train_svm import (DEFAULT_PAIRS, DEFAULT_REPORT_DIR, DEFAULT_SOURCE_ROOT, LLM_PREFIX,
                          LLM_ROOT, PROJECT_ROOT, SEED, _load_dataset)

sys.path.insert(0, str(PROJECT_ROOT / "string_matching"))
import string_matching as sm  # noqa: E402

NAMA = {0: "Tidak Mirip", 1: "Mirip", 2: "Sangat Mirip"}


# Membentuk ulang data uji (633 pasangan) dan pasangan lintas soal (158) dengan seed yang sama
def data_uji(cross_ratio=DEFAULT_RATIO):
    rows, groups = _load_dataset(DEFAULT_PAIRS, derive_training_rows)[:2]
    l_rows, l_groups = _load_dataset(Path(LLM_ROOT) / "pasangan_detail.csv", derive_training_rows, LLM_PREFIX)[:2]
    rows, group_list = rows + l_rows, groups + l_groups
    y = np.asarray([int(r["label"]) for r in rows], dtype=int)
    train_idx, val_idx, test_idx = group_aware_split(y, np.asarray(group_list, dtype=object), seed=SEED)
    pairs = [(r["file_1"], r["file_2"]) for r in rows]
    test = [(pairs[i], int(y[i]), rows[i]["dataset"]) for i in test_idx]

    cross = []
    known, all_pairs, all_groups = list(pairs), list(pairs), list(group_list)
    for salt, (name, idx) in enumerate((("train", train_idx), ("validation", val_idx), ("test", test_idx)), 1):
        count = int(round(len(idx) * cross_ratio))
        new = cross_assignment_negatives(all_pairs, all_groups, idx, count, seed=SEED + salt, existing=known)
        for a, b, group in new:
            all_pairs.append((a, b))
            all_groups.append(group)
        known += [(a, b) for a, b, _ in new]
        if name == "test":
            cross = [((a, b), LABEL_TIDAK_MIRIP, "lintas_soal") for a, b, _ in new]
    return test, cross


# Menjalankan string matching pada setiap pasangan data uji
def jalankan_string_matching(items, resolver, l_resolver):
    hasil = []
    for (a, b), label, dataset in items:
        sumber = []
        for key in (a, b):
            sumber.append(l_resolver.read(key[len(LLM_PREFIX):]) if key.startswith(LLM_PREFIX) else resolver.read(key))
        nilai = sm.similarity(sm.preprocessing(sumber[0]), sm.preprocessing(sumber[1]))
        hasil.append({"file_a": a, "file_b": b, "dataset": dataset, "label": label,
                      "similarity_persen": round(nilai, 2), "prediksi": sm.kategori(nilai)})
    return hasil


def cetak_metrik(judul, metrik):
    print(f"\n{judul}")
    print(f"  akurasi   : {metrik['akurasi']:.4f}")
    print(f"  F1-macro  : {metrik['f1_macro_3_kelas']:.4f}")
    for k in (0, 1, 2):
        p = metrik["per_kelas"][k]
        print(f"  {NAMA[k]:12s} precision {p['precision']:.4f} | recall {p['recall']:.4f} | "
              f"F1 {p['f1']:.4f} | jumlah {p['jumlah']}")
    print(f"  confusion matrix (baris = label, kolom = prediksi): {metrik['confusion_matrix']}")


# Menampilkan metrik CodeBERT + SVM dari laporan pelatihan sebagai pembanding
def cetak_svm(report_path):
    if not report_path.is_file():
        print(f"\n(Laporan CodeBERT + SVM tidak ditemukan: {report_path})")
        return None
    entry = json.loads(report_path.read_text(encoding="utf-8"))["comparison"][0]
    test = entry["test"]
    print("\nCodeBERT + SVM, data uji (dari training_report.json)")
    print(f"  akurasi   : {test['accuracy']:.4f}")
    print(f"  precision : {test['precision_macro']:.4f} (macro)")
    print(f"  recall    : {test['recall_macro']:.4f} (macro)")
    print(f"  F1-macro  : {test['f1_macro']:.4f}")
    report = test["classification_report"]
    for nama in NAMA.values():
        p = report[nama]
        print(f"  {nama:12s} precision {p['precision']:.4f} | recall {p['recall']:.4f} | "
              f"F1 {p['f1-score']:.4f} | jumlah {int(p['support'])}")
    print(f"  confusion matrix (baris = label, kolom = prediksi): {test['confusion_matrix']}")
    if entry.get("test_lintas_soal"):
        c = entry["test_lintas_soal"]
        print(f"  uji lintas soal: {c['benar_tidak_mirip']}/{c['pairs']} benar Tidak Mirip")
    return entry


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--report", default=str(DEFAULT_REPORT_DIR / "training_report.json"))
    parser.add_argument("--output", default=str(PROJECT_ROOT / "reports/ml/perbandingan_string_matching"))
    args = parser.parse_args(argv)

    test, cross = data_uji()
    with SourceResolver(DEFAULT_SOURCE_ROOT) as resolver, SourceResolver(LLM_ROOT) as l_resolver:
        hasil_test = jalankan_string_matching(test, resolver, l_resolver)
        hasil_cross = jalankan_string_matching(cross, resolver, l_resolver)

    print(f"Data uji: {len(hasil_test)} pasangan | uji lintas soal: {len(hasil_cross)} pasangan")
    cetak_svm(Path(args.report))
    metrik = sm.evaluasi([h["label"] for h in hasil_test], [h["prediksi"] for h in hasil_test])
    cetak_metrik("String matching, data uji", metrik)
    benar_cross = sum(1 for h in hasil_cross if h["prediksi"] == LABEL_TIDAK_MIRIP)
    print(f"  uji lintas soal: {benar_cross}/{len(hasil_cross)} benar Tidak Mirip")

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    with (output / "pasangan.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(hasil_test[0].keys()))
        writer.writeheader()
        writer.writerows(hasil_test + hasil_cross)
    (output / "ringkasan.json").write_text(json.dumps({
        "data_uji": metrik, "lintas_soal": {"pairs": len(hasil_cross), "benar_tidak_mirip": benar_cross},
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nHasil: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
