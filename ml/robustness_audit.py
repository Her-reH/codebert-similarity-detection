"""Audit ketahanan deteksi terhadap teknik penyamaran plagiarisme dan tuduhan palsu.

Jalankan di komputer yang memiliki CodeBERT:

    python -m ml.robustness_audit                      # basis = 6 solusi independen di uji1
    python -m ml.robustness_audit --bases folder_lain/*.py --seeds 5

Skenario:
  A. Serangan penyamaran (harus TERDETEKSI, label >= Mirip): file dasar dibandingkan
     dengan versi yang disamarkan (format, ganti nama, komentar, ubah urutan,
     restrukturisasi, kode mati, ubah pesan print, sisip print, gabungan berat).
  B. Salin sebagian: separuh awal dari file A + separuh akhir dari file B.
  C. Solusi independen (harus TIDAK MIRIP).
  D. Template dosen: semua mahasiswa memakai kerangka yang sama lalu menulis sisanya
     sendiri. Diuji tanpa dan dengan template; dengan template harus TIDAK MIRIP.

Output: reports/ml/robustness/robustness.md dan robustness.json, plus contoh file
serangan di reports/ml/robustness/samples/.
"""
from __future__ import annotations

import argparse
import ast
import json
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from ml.labels import LABEL_NAMES

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BASES = ["mhs_01.py", "mhs_03.py", "mhs_04.py", "mhs_05.py", "mhs_06.py", "mhs_07.py"]

ATTACKS = [
    # nama, transformasi, kelas yang diharapkan (None = cukup terdeteksi >= Mirip)
    ("L1 format", ("format",), 2),
    ("L2 ganti nama identifier", ("rename",), 2),
    ("L3 tambah komentar", ("comments", "format"), 2),
    ("L4 ubah urutan + sintaks kecil", ("import_order", "swap_statements", "minor_syntax"), 1),
    ("L6 restrukturisasi", ("rename", "wrap_tail", "swap_statements", "logic", "comments"), 1),
    ("Sisip kode mati", ("dead_code",), None),
    ("Ubah teks pesan print", ("change_strings",), None),
    ("Sisip print tambahan", ("debug_prints",), None),
    ("Gabungan berat", ("rename", "dead_code", "change_strings", "debug_prints",
                        "swap_statements", "logic", "comments", "format"), None),
]


def _split_statements(source):
    """Pisahkan source menjadi daftar teks statement top-level (dengan baris aslinya)."""
    tree = ast.parse(source)
    lines = source.splitlines(keepends=True)
    blocks = []
    for node in tree.body:
        start = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
        blocks.append((node, "".join(lines[start - 1:node.end_lineno])))
    return blocks


def _is_import(node):
    return isinstance(node, (ast.Import, ast.ImportFrom))


def partial_copy(source_a, source_b, fraction=0.5):
    """Separuh awal statement A + separuh akhir statement B (salin sebagian)."""
    a, b = _split_statements(source_a), _split_statements(source_b)
    cut_a, cut_b = int(len(a) * fraction), int(len(b) * fraction)
    imports_b = [text for node, text in b[cut_b:] if _is_import(node)]
    body = [text for _node, text in a[:cut_a]] + imports_b + [text for node, text in b[cut_b:] if not _is_import(node)]
    return "\n".join(body) + "\n"


def template_scenario(sources, fraction=0.35):
    """Template = import + awal file pertama; mahasiswa = template + sisa solusinya sendiri."""
    first = _split_statements(sources[0])
    cut = max(1, int(len(first) * fraction))
    template = "\n".join(text for _node, text in first[:cut]) + "\n"
    students = []
    for source in sources[1:]:
        blocks = _split_statements(source)
        own_cut = max(1, int(len(blocks) * fraction))
        rest = [text for node, text in blocks[own_cut:] if not _is_import(node)]
        students.append(template + "\n" + "\n".join(rest) + "\n")
    return template, students


def _class_detail(detector, batch, index_a, extra=None, index_b=None, template=None):
    """Analisis seperti di aplikasi: dalam konteks satu kelas (kode umum & template)."""
    from ml.linecover import common_evidence_signatures
    from ml.submission_guard import check_source, template_signatures

    files = list(batch) + ([extra] if extra is not None else [])
    if index_b is None:
        index_b = len(files) - 1
    sigs = template_signatures([template]) if template else frozenset()
    texts = [check_source(text, sigs).text for text in files]
    common = set(common_evidence_signatures(texts))
    return detector.detail(files[index_a], files[index_b], common=common,
                           template_sources=[template] if template else [], batch_size=len(files),
                           class_sources=files)


def run(bases, seeds=3, detector=None, output_dir=None, model_path=None):
    from scripts.generate_benchmark import make_variant
    from ml.preprocessing import read_source

    if detector is None:
        from ml.detector import SimilarityDetector
        detector = SimilarityDetector(model_path=model_path)
        detector.load()
    sources = {Path(p).name: read_source(Path(p)) for p in bases}
    names = sorted(sources)
    output_dir = Path(output_dir) if output_dir else PROJECT_ROOT / "reports/ml/robustness"
    samples = output_dir / "samples"
    samples.mkdir(parents=True, exist_ok=True)

    rows = []

    def record(scenario, group, file_a, file_b, result, expected_class, must_detect):
        label = result["label"]
        if must_detect:
            ok = label >= 1
        else:
            ok = label == 0
        exact = None if expected_class is None else (label == expected_class)
        rows.append({
            "skenario": scenario, "kelompok": group, "file_a": file_a, "file_b": file_b,
            "prediksi": LABEL_NAMES[label], "label": label, "lolos": ok,
            "prediksi_svm": LABEL_NAMES[result["raw_svm_label"]], "dinaikkan": bool(result.get("escalation_note")),
            "kelas_tepat": exact, "cosine_whitened": round(result["cosine_whitened"], 4),
            "skor_pendukung": round(result["similarity_score"], 2),
            "peringatan": result.get("review_flag") or "",
        })

    # A. Serangan penyamaran
    for attack_index, (name, transforms, expected) in enumerate(ATTACKS):
        for base_index, base_name in enumerate(names):
            for seed in range(seeds):
                attacked, applied = make_variant(sources[base_name], transforms,
                                                 10_000 + attack_index * 100 + base_index * 10 + seed)
                if seed == 0 and base_index == 0:
                    (samples / f"{attack_index:02d}_{name.replace(' ', '_').replace('/', '_')}.py").write_text(
                        attacked, encoding="utf-8")
                result = _class_detail(detector, [sources[n] for n in names], base_index, attacked)
                record("A. " + name, "penyamaran", base_name, f"{base_name}+serangan#{seed}", result,
                       expected, True)

    # B. Salin sebagian
    for a, b in combinations(names, 2):
        mixed = partial_copy(sources[a], sources[b])
        result = _class_detail(detector, [sources[n] for n in names], names.index(a), mixed)
        record("B. Salin sebagian (50%)", "sebagian", a, f"{a}[awal]+{b}[akhir]", result, None, True)

    # C. Solusi independen
    for a, b in combinations(names, 2):
        batch = [sources[n] for n in names]
        result = _class_detail(detector, batch, names.index(a), None, names.index(b))
        record("C. Solusi independen", "negatif", a, b, result, 0, False)

    # D. Template dosen
    template, students = template_scenario([sources[n] for n in names])
    (samples / "template_dosen.py").write_text(template, encoding="utf-8")
    for i, j in combinations(range(len(students)), 2):
        without = _class_detail(detector, students, i, None, j, template=None)
        record("D1. Kerangka sama, TANPA template", "template", f"mhs_t{i}", f"mhs_t{j}", without, 0, False)
        with_template = _class_detail(detector, students, i, None, j, template=template)
        record("D2. Kerangka sama, DENGAN template", "template", f"mhs_t{i}", f"mhs_t{j}", with_template, 0, False)

    summary = defaultdict(lambda: {"n": 0, "lolos": 0, "kelas_tepat": 0, "kelas_dinilai": 0})
    for row in rows:
        item = summary[row["skenario"]]
        item["n"] += 1
        item["lolos"] += int(row["lolos"])
        if row["kelas_tepat"] is not None:
            item["kelas_dinilai"] += 1
            item["kelas_tepat"] += int(row["kelas_tepat"])
    report = {"bases": names, "seeds": seeds, "summary": summary, "rows": rows}
    (output_dir / "robustness.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    (output_dir / "robustness.md").write_text(_markdown(summary, rows), encoding="utf-8")
    return summary, rows, output_dir


def _markdown(summary, rows):
    lines = ["# Audit ketahanan deteksi", "",
             "| Skenario | n | Lolos | Tingkat lolos | Kelas tepat |", "|---|---|---|---|---|"]
    for name, item in summary.items():
        exact = (f"{item['kelas_tepat']}/{item['kelas_dinilai']}" if item["kelas_dinilai"] else "-")
        lines.append(f"| {name} | {item['n']} | {item['lolos']} | {100 * item['lolos'] / item['n']:.1f}% | {exact} |")
    lines += ["", "Lolos: skenario A/B = terdeteksi (Mirip atau Sangat Mirip); C/D = Tidak Mirip.", "",
              "## Kasus gagal", ""]
    failed = [row for row in rows if not row["lolos"]]
    if not failed:
        lines.append("Tidak ada.")
    for row in failed[:60]:
        lines.append(f"- {row['skenario']}: {row['file_a']} vs {row['file_b']} -> {row['prediksi']} "
                     f"(cosine {row['cosine_whitened']}, skor {row['skor_pendukung']})")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Audit ketahanan deteksi plagiarisme.")
    parser.add_argument("--bases", nargs="*", default=None, help="Solusi independen (minimal 3 file)")
    parser.add_argument("--seeds", type=int, default=3)
    parser.add_argument("--output", default=None)
    parser.add_argument("--model", default=None, help="Path model .joblib (default: model produksi)")
    args = parser.parse_args(argv)
    bases = args.bases or [str(PROJECT_ROOT / "uji1" / n) for n in DEFAULT_BASES]
    if len(bases) < 3:
        parser.error("Minimal 3 file dasar.")
    summary, rows, output_dir = run(bases, args.seeds, output_dir=args.output, model_path=args.model)
    print(f"{'Skenario':42s} {'n':>4s} {'lolos':>6s}")
    for name, item in summary.items():
        print(f"{name:42s} {item['n']:4d} {100 * item['lolos'] / item['n']:5.1f}%")
    failed = sum(1 for row in rows if not row["lolos"])
    print(f"\nKasus gagal: {failed}. Laporan: {output_dir / 'robustness.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
