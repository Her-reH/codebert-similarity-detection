"""Bangun dataset LLM dari jawaban model bahasa (lihat data/dataset/Machine_Learning/LLM/PROMPT.md).

    python scripts/build_llm_dataset.py
    python scripts/build_llm_dataset.py --verify-run   # jalankan varian, cek output sama

Alur:
  1. Pecah blok "===== FILE: Txx_topik/nama.py =====" di jawaban_llm/*.txt|*.md menjadi
     sumber/<topik>/<nama>.py (file tidak valid dicatat, tidak dipakai).
  2. Untuk tiap topik: salin solusi asli ke files/<topik>/ lalu buat varian plagiat
     otomatis dari solusi_1 dan solusi_2 (level 1-6, kode mati, ubah pesan, gabungan,
     salin sebagian).
  3. Bentuk pasangan berlabel dari ASAL-USUL file:
       - dua solusi independen (termasuk varian/tulis ulang dari sumber berbeda) -> Label 0
       - turunan dari sumber yang sama -> Label 1, Kind memuat levelN
         (level 1-3 -> Sangat Mirip, 4-6 -> Mirip; aturan hf_levels yang sama)
  4. Saring label meragukan: solusi "independen" yang terlalu mirip (LLM sering
     konvergen) dan tulis ulang yang tidak setia pada sumbernya dibuang dan dilaporkan.
  5. Tulis pasangan_detail.csv (File_1, File_2, Label, Kind, Group) dan laporan_dataset.md.

Grup = topik, dan semua file satu topik berada di files/<topik>/, sehingga split
group-aware pada trainer tidak membocorkan topik yang sama ke train dan test.
"""
from __future__ import annotations

import argparse
import ast
import csv
import re
import shutil
import sys
import zlib
from collections import Counter
from itertools import combinations
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

DATASET_DIR = PROJECT_ROOT / "data" / "dataset" / "Machine_Learning" / "LLM"
# Isi blok tidak boleh melewati header FILE berikutnya: blok yang terpotong (jawaban LLM
# berhenti di tengah file lalu file itu ditulis ulang setelah "lanjut") diabaikan tanpa
# menelan blok lengkap sesudahnya.
BLOCK = re.compile(
    r"^=+\s*FILE\s*:\s*(?P<path>[^\n=]+?)\s*=+\s*$\n"
    r"(?P<code>(?:(?!^=+\s*FILE\s*:).)*?)"
    r"^=+\s*(?:SELESAI|END)\s*=+\s*$",
    re.MULTILINE | re.DOTALL,
)
NAME = re.compile(r"^(T\d{2}_[a-z0-9_]+)/(solusi_[1-4]|tulis_ulang_[12])\.py$")
INDEPENDENT = ("solusi_1", "solusi_2", "solusi_3", "solusi_4")

# Varian otomatis dari solusi_1 dan solusi_2: (nama, transformasi, level, jenis)
VARIANTS = [
    ("L1", ("format",), 1, "format"),
    ("L2", ("rename",), 2, "ganti-nama"),
    ("L3", ("comments", "format"), 3, "komentar"),
    ("L4", ("import_order", "swap_statements", "minor_syntax"), 4, "urutan"),
    ("L6", ("rename", "wrap_tail", "swap_statements", "logic", "comments"), 6, "restrukturisasi"),
    ("MATI", ("dead_code",), 5, "kode-mati"),
    ("PESAN", ("change_strings",), 5, "ubah-pesan"),
    ("GAB", ("rename", "dead_code", "change_strings", "debug_prints", "swap_statements",
             "logic", "comments", "format"), 6, "gabungan"),
]
VARIANT_PAIRS = [("L1", "L3"), ("L2", "L4"), ("L2", "L6"), ("L3", "GAB")]

# Ambang penyaringan (sama dengan jaring pengaman struktural agar konsisten).
INDEP_MAX_LCS = 0.45
INDEP_MAX_COVERAGE_MIN = 50.0
# Tulis ulang harus setia pada sumbernya SECARA RELATIF: lebih mirip ke sumber daripada
# ke solusi independen lain di topik yang sama (solusi soal yang sama wajar berbagi
# beberapa literal umum seperti seed 42 atau test_size 0.2).
REWRITE_MIN_JACCARD = 0.15         # minimum mutlak kesamaan literal khas ke sumber
REWRITE_MIN_LCS = 0.30             # atau minimum mutlak LCS ke sumber
REWRITE_RELATIVE_FACTOR = 1.5      # Jaccard ke sumber >= 1,5 x Jaccard terbaik ke solusi lain

# Deteksi dataset hasil template/script generator (bukan solusi independen sungguhan).
TEMPLATE_MAX_FILTERED_SHARE = 0.30  # > 30% pasangan independen terbuang -> curiga template
TEMPLATE_CROSS_TOPIC_LCS = 0.45     # solusi dari topik BERBEDA tidak wajar semirip ini


def strip_fences(code: str) -> str:
    lines = code.strip("\n").split("\n")
    if lines and lines[0].strip().startswith("```"):
        lines = lines[1:]
    if lines and lines[-1].strip().startswith("```"):
        lines = lines[:-1]
    return "\n".join(lines).rstrip() + "\n"


def import_answers(dataset_dir: Path):
    """Pecah jawaban LLM menjadi sumber/<topik>/<nama>.py. Kembalikan laporan impor."""
    answers = sorted(p for p in (dataset_dir / "jawaban_llm").glob("*") if p.suffix.lower() in (".txt", ".md"))
    source_dir = dataset_dir / "sumber"
    report = {"jawaban": len(answers), "blok": 0, "disimpan": 0, "ditimpa": 0, "ditolak": []}
    seen = set()
    for answer in answers:
        text = answer.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
        for match in BLOCK.finditer(text):
            report["blok"] += 1
            path = match.group("path").strip().replace("\\", "/")
            if path.endswith(".py") is False:
                path += ".py"
            found = NAME.match(path)
            if not found:
                report["ditolak"].append((answer.name, path, "nama file/topik tidak sesuai format"))
                continue
            code = strip_fences(match.group("code"))
            try:
                ast.parse(code)
            except SyntaxError as error:
                report["ditolak"].append((answer.name, path, f"syntax error baris {error.lineno}"))
                continue
            if len(code.strip().splitlines()) < 15:
                report["ditolak"].append((answer.name, path, "terlalu pendek (< 15 baris)"))
                continue
            target = source_dir / found.group(1) / f"{found.group(2)}.py"
            target.parent.mkdir(parents=True, exist_ok=True)
            if path in seen:
                report["ditimpa"] += 1
            seen.add(path)
            target.write_text(code, encoding="utf-8")
            report["disimpan"] += 1
    return report


def _pair_stats(text_a, text_b):
    from ml.feature_engineering import pair_metric_values
    from ml.linecover import matched_line_groups
    from ml.literal_evidence import distinctive_literals

    metrics = pair_metric_values(text_a, text_b)
    groups = matched_line_groups(text_a, text_b)
    shared = distinctive_literals(text_a) & distinctive_literals(text_b)
    union = distinctive_literals(text_a) | distinctive_literals(text_b)
    return {
        "lcs": metrics["line_lcs_similarity"],
        "cov_min": min(groups["coverage_a"], groups["coverage_b"]),
        "shared_literals": len(shared),
        "literal_jaccard": len(shared) / len(union) if union else 0.0,
    }


def build_topic(topic_dir: Path, files_dir: Path, seed: int, verify_run: bool):
    """Kembalikan (pasangan, catatan) untuk satu topik."""
    from ml.robustness_audit import partial_copy
    from scripts.generate_benchmark import _run, make_variant

    topic = topic_dir.name
    out_dir = files_dir / topic
    out_dir.mkdir(parents=True, exist_ok=True)
    texts = {p.stem: p.read_text(encoding="utf-8") for p in sorted(topic_dir.glob("*.py"))}
    notes = []
    origin = {}      # nama file -> sumber asal (solusi_k) untuk penentuan label
    level = {}       # nama file -> level transformasi terhadap sumbernya
    kind_of = {}     # nama file -> jenis transformasi

    for name, text in texts.items():
        (out_dir / f"{name}.py").write_text(text, encoding="utf-8")
        if name.startswith("solusi_"):
            origin[name], level[name], kind_of[name] = name, 0, "asli"
        else:  # tulis_ulang_k berasal dari solusi_k
            source = "solusi_" + name[-1]
            if source not in texts:
                notes.append(f"{name}: dilewati, sumber {source} tidak ada")
                continue
            stats = _pair_stats(texts[source], text)
            others = [_pair_stats(texts[o], text) for o in INDEPENDENT if o in texts and o != source]
            best_jac = max((o["literal_jaccard"] for o in others), default=0.0)
            best_lcs = max((o["lcs"] for o in others), default=0.0)
            absolute_ok = stats["literal_jaccard"] >= REWRITE_MIN_JACCARD or stats["lcs"] >= REWRITE_MIN_LCS
            relative_ok = (stats["literal_jaccard"] >= REWRITE_RELATIVE_FACTOR * best_jac
                           and stats["lcs"] >= best_lcs)
            if not (absolute_ok and relative_ok):
                notes.append(f"{name}: dibuang, tidak setia pada {source} (literal {stats['literal_jaccard']:.2f} "
                             f"vs solusi lain {best_jac:.2f}, LCS {stats['lcs']:.2f} vs {best_lcs:.2f})")
                continue
            origin[name], level[name], kind_of[name] = source, 6, "tulis-ulang"

    independents = [n for n in INDEPENDENT if n in texts]
    # Solusi "independen" yang terlalu mirip: pasangan dibuang dari negatif.
    too_similar = set()
    for a, b in combinations(independents, 2):
        stats = _pair_stats(texts[a], texts[b])
        if stats["lcs"] >= INDEP_MAX_LCS and stats["cov_min"] >= INDEP_MAX_COVERAGE_MIN:
            too_similar.add(frozenset((a, b)))
            notes.append(f"{a} vs {b}: tidak dipakai sebagai negatif, terlalu mirip "
                         f"(LCS {stats['lcs']:.2f}, cakupan {stats['cov_min']:.0f}%)")

    base_runs = {}
    for source in ("solusi_1", "solusi_2"):
        if source not in texts:
            continue
        variant_names = {}
        for index, (tag, transforms, lvl, jenis) in enumerate(VARIANTS):
            try:
                text, applied = make_variant(texts[source], transforms,
                                             seed * 10_000 + zlib.crc32(topic.encode()) % 1000 * 10 + index)
            except SyntaxError:
                continue
            if not applied or text == texts[source]:
                continue
            name = f"{source}__{tag}"
            (out_dir / f"{name}.py").write_text(text, encoding="utf-8")
            origin[name], level[name], kind_of[name] = source, lvl, jenis
            variant_names[tag] = name
            if verify_run and lvl and jenis not in ("ubah-pesan", "gabungan"):
                base_runs.setdefault(source, _run(out_dir / f"{source}.py"))
                if _run(out_dir / f"{name}.py") != base_runs[source]:
                    notes.append(f"{name}: perilaku berbeda dari {source} saat dijalankan (tetap dipakai)")
        # Salin sebagian: separuh solusi ini + separuh solusi independen lain.
        donor = next((n for n in independents if n != source and frozenset((n, source)) not in too_similar), None)
        if donor:
            try:
                mixed = partial_copy(texts[source], texts[donor])
                ast.parse(mixed)
                name = f"{source}__SEBAGIAN"
                (out_dir / f"{name}.py").write_text(mixed, encoding="utf-8")
                origin[name], level[name], kind_of[name] = source, 5, "sebagian"
                origin[name + "@donor"] = donor
            except SyntaxError:
                pass

    def key(name):
        return f"files/{topic}/{name}.py"

    pairs = []
    members = [n for n in origin if "@" not in n]

    def add(a, b, label, kind):
        pairs.append({"File_1": key(a), "File_2": key(b), "Label": label, "Kind": kind, "Group": topic})

    # Positif: sumber vs turunannya, dan turunan vs turunan dari sumber yang sama.
    for name in members:
        if level[name] == 0:
            continue
        source = origin[name]
        add(source, name, 1, f"{kind_of[name]}-level{level[name]}")
        donor = origin.get(name + "@donor")
        if donor:
            add(donor, name, 1, "sebagian-donor-level5")
    for source in ("solusi_1", "solusi_2"):
        for tag_a, tag_b in VARIANT_PAIRS:
            a, b = f"{source}__{tag_a}", f"{source}__{tag_b}"
            if a in origin and b in origin:
                add(a, b, 1, f"varian-vs-varian-level{max(level[a], level[b])}")
        rewrite = "tulis_ulang_" + source[-1]
        gab = f"{source}__GAB"
        if rewrite in origin and gab in origin:
            add(rewrite, gab, 1, "tulis-ulang-vs-varian-level6")

    # Negatif: solusi independen, dan noise/turunan dari sumber berbeda.
    for a, b in combinations(independents, 2):
        if frozenset((a, b)) not in too_similar:
            add(a, b, 0, "independen")
    for name in members:
        if level[name] == 0:
            continue
        source = origin[name]
        donor = origin.get(name + "@donor")
        for other in independents:
            if other in (source, donor) or frozenset((other, source)) in too_similar:
                continue
            if kind_of[name] in ("gabungan", "tulis-ulang", "ganti-nama"):
                add(other, name, 0, f"independen-vs-{kind_of[name]}")
    rewrites = [n for n in members if kind_of.get(n) == "tulis-ulang"]
    for a, b in combinations(rewrites, 2):
        if origin[a] != origin[b] and frozenset((origin[a], origin[b])) not in too_similar:
            add(a, b, 0, "tulis-ulang-beda-sumber")
    return pairs, notes


def template_check(source_dir: Path, independent_total: int, filtered: int):
    """Kembalikan daftar peringatan bila dataset tampak dibuat dari satu template."""
    from ml.feature_engineering import pair_metric_values

    warnings = []
    if independent_total and filtered / independent_total > TEMPLATE_MAX_FILTERED_SHARE:
        warnings.append(
            f"{filtered} dari {independent_total} pasangan solusi independen terlalu mirip "
            f"({100 * filtered / independent_total:.0f}%). Solusi kemungkinan besar TIDAK ditulis "
            "secara mandiri (template atau script generator)."
        )
    firsts = [p / "solusi_1.py" for p in sorted(source_dir.glob("T*")) if (p / "solusi_1.py").exists()]
    scores = []
    for a, b in zip(firsts, firsts[1:]):
        scores.append(pair_metric_values(a.read_text(encoding="utf-8"), b.read_text(encoding="utf-8"))
                      ["line_lcs_similarity"])
    if scores:
        scores.sort()
        median = scores[len(scores) // 2]
        if median >= TEMPLATE_CROSS_TOPIC_LCS:
            warnings.append(
                f"Solusi dari topik BERBEDA rata-rata semirip LCS {median:.2f}; kode independen asli "
                "biasanya di bawah 0,30. Ada kerangka/header yang sama di semua file."
            )
    return warnings


TEMPLATE_BLOCK = 3            # mode template: topik dikelompokkan per 3 untuk pasangan beda topik
TEMPLATE_NEG_MAX_LCS = 0.30   # negatif hanya bila jelas berbeda
TEMPLATE_VERY_SIMILAR_COVERAGE = 80.0  # bungkus ulang dengan cakupan >= 80% -> Sangat Mirip


def _template_relabel(source_dir: Path, files_dir: Path, topics, all_pairs):
    """Mode template: solusi 'independen' yang ternyata hasil satu template dijadikan positif.

    - pasangan solusi satu topik yang terlalu mirip -> positif: cakupan >= 80% Sangat Mirip, sisanya Mirip
    - negatif satu topik hanya dipertahankan bila LCS < 0,30
    - negatif tambahan: solusi dari topik berbeda dalam satu blok (LCS < 0,30)
    File dipindah ke files/<blok>/<topik>__<nama>.py agar pasangan beda topik tetap dalam satu grup.
    """
    blocks = {t.name: f"B{i // TEMPLATE_BLOCK + 1:02d}" for i, t in enumerate(topics)}

    def remap(key):
        _files, topic, name = key.split("/", 2)
        return f"files/{blocks[topic]}/{topic}__{name}"

    stats_cache = {}

    def stats(topic_a, a, topic_b, b):
        k = (topic_a, a, topic_b, b)
        if k not in stats_cache:
            stats_cache[k] = _pair_stats((source_dir / topic_a / f"{a}.py").read_text(encoding="utf-8"),
                                         (source_dir / topic_b / f"{b}.py").read_text(encoding="utf-8"))
        return stats_cache[k]

    pairs = []
    for pair in all_pairs:
        if pair["Label"] == 0:
            if pair["Kind"] != "independen":
                continue
            topic = pair["Group"]
            a, b = Path(pair["File_1"]).stem, Path(pair["File_2"]).stem
            if stats(topic, a, topic, b)["lcs"] >= TEMPLATE_NEG_MAX_LCS:
                continue
        pairs.append(dict(pair))
    for topic_dir in topics:
        names = [n for n in INDEPENDENT if (topic_dir / f"{n}.py").exists()]
        for a, b in combinations(names, 2):
            st = stats(topic_dir.name, a, topic_dir.name, b)
            if st["lcs"] >= INDEP_MAX_LCS and st["cov_min"] >= INDEP_MAX_COVERAGE_MIN:
                # Badan kode hampir utuh (>= 80% baris) = salinan ringan -> Sangat Mirip (level 3),
                # konsisten dengan label folder uji (cakupan ~90% = Sangat Mirip). Sisanya Mirip (level 5).
                lvl = 3 if st["cov_min"] >= TEMPLATE_VERY_SIMILAR_COVERAGE else 5
                pairs.append({"File_1": f"files/{topic_dir.name}/{a}.py", "File_2": f"files/{topic_dir.name}/{b}.py",
                              "Label": 1, "Kind": f"bungkus-ulang-level{lvl}", "Group": topic_dir.name})
    by_block = {}
    for t in topics:
        by_block.setdefault(blocks[t.name], []).append(t)
    for block_topics in by_block.values():
        for ta, tb in combinations(block_topics, 2):
            for a in INDEPENDENT:
                for b in INDEPENDENT:
                    if not ((ta / f"{a}.py").exists() and (tb / f"{b}.py").exists()):
                        continue
                    if stats(ta.name, a, tb.name, b)["lcs"] < TEMPLATE_NEG_MAX_LCS:
                        pairs.append({"File_1": f"files/{ta.name}/{a}.py", "File_2": f"files/{tb.name}/{b}.py",
                                      "Label": 0, "Kind": "beda-topik", "Group": ta.name})
    for pair in pairs:
        pair["File_1"], pair["File_2"] = remap(pair["File_1"]), remap(pair["File_2"])
        pair["Group"] = blocks[pair["Group"]]
    for topic_dir in topics:  # pindahkan file ke folder blok
        src = files_dir / topic_dir.name
        if not src.is_dir():
            continue
        dst = files_dir / blocks[topic_dir.name]
        dst.mkdir(parents=True, exist_ok=True)
        for f in src.glob("*.py"):
            f.replace(dst / f"{topic_dir.name}__{f.name}")
        src.rmdir()
    return pairs


def build(dataset_dir=DATASET_DIR, seed=42, verify_run=False, mode="normal"):
    dataset_dir = Path(dataset_dir)
    imported = import_answers(dataset_dir)
    source_dir, files_dir = dataset_dir / "sumber", dataset_dir / "files"
    if files_dir.exists():
        shutil.rmtree(files_dir)
    topics = sorted(p for p in source_dir.glob("T*") if p.is_dir()) if source_dir.exists() else []
    all_pairs, notes, per_topic = [], {}, {}
    for topic_dir in topics:
        independents = [n for n in INDEPENDENT if (topic_dir / f"{n}.py").exists()]
        if len(independents) < 2:
            notes[topic_dir.name] = ["dilewati: kurang dari 2 solusi independen"]
            continue
        pairs, topic_notes = build_topic(topic_dir, files_dir, seed, verify_run)
        all_pairs += pairs
        notes[topic_dir.name] = topic_notes
        per_topic[topic_dir.name] = Counter(p["Label"] for p in pairs)

    independent_total = sum(len([n for n in INDEPENDENT if (t / f"{n}.py").exists()]) * (
        len([n for n in INDEPENDENT if (t / f"{n}.py").exists()]) - 1) // 2 for t in topics)
    filtered = sum(1 for items in notes.values() for item in items if "terlalu mirip" in item)
    warnings = template_check(source_dir, independent_total, filtered) if topics else []
    notes["__peringatan__"] = warnings
    if mode == "template" and topics:
        all_pairs = _template_relabel(source_dir, files_dir, topics, all_pairs)
        notes["__mode__"] = ["template"]
        per_topic = {}
        for p in all_pairs:
            per_topic.setdefault(p["Group"], Counter())[p["Label"]] += 1
    csv_path = dataset_dir / "pasangan_detail.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["File_1", "File_2", "Label", "Kind", "Group"])
        writer.writeheader()
        writer.writerows(all_pairs)
    _write_report(dataset_dir, imported, all_pairs, notes, per_topic)
    return imported, all_pairs, notes


def _three_class(pairs):
    from ml.dataset_builder import derive_training_rows
    rows = [{"file_1": p["File_1"], "file_2": p["File_2"], "label": str(p["Label"]),
             "group": p["Group"], "row_number": i, "raw": p} for i, p in enumerate(pairs, 2)]
    if not rows:
        return Counter()
    try:
        derived, _summary = derive_training_rows(rows)
    except ValueError:  # salah satu kelas kosong (mis. semua negatif tersaring)
        return Counter(int(r["label"]) for r in rows if str(r.get("label", "")).lstrip("-").isdigit())
    return Counter(int(r["label"]) for r in derived)


def _write_report(dataset_dir, imported, pairs, notes, per_topic):
    classes = _three_class(pairs)
    kinds = Counter(p["Kind"].split("-level")[0] for p in pairs)
    warnings = notes.get("__peringatan__") or []
    lines = ["# Laporan dataset LLM", ""]
    if notes.get("__mode__") == ["template"]:
        lines += ["## Mode template", "",
                  "Solusi 'independen' terdeteksi berasal dari satu template, sehingga dilabel ulang:",
                  "pasangan solusi satu topik yang terlalu mirip menjadi Sangat Mirip bila cakupan >= 80%, selain itu Mirip,",
                  "negatif diambil dari solusi topik berbeda dalam blok 3 topik (LCS < 0,30).", ""]
        warnings = []
    if warnings:
        lines += ["## PERINGATAN: dataset tidak layak dipakai untuk melatih", ""]
        lines += [f"- {w}" for w in warnings]
        lines += ["", "Bangkitkan ulang dengan PROMPT.md terbaru (setiap file ditulis langsung di chat).", ""]
    lines += [
        f"- File jawaban LLM: {imported['jawaban']}, blok kode: {imported['blok']}, "
        f"disimpan: {imported['disimpan']}, ditimpa (duplikat): {imported['ditimpa']}, "
        f"ditolak: {len(imported['ditolak'])}",
        f"- Topik terpakai: {len(per_topic)}, total pasangan: {len(pairs)}",
        f"- Distribusi 3 kelas (aturan hf_levels): Tidak Mirip {classes.get(0, 0)}, "
        f"Mirip {classes.get(1, 0)}, Sangat Mirip {classes.get(2, 0)}", "",
        "## Jenis pasangan", "",
    ] + [f"- {k}: {v}" for k, v in sorted(kinds.items())] + ["", "## Per topik", ""]
    for topic, counts in sorted(per_topic.items()):
        lines.append(f"- {topic}: negatif {counts.get(0, 0)}, positif {counts.get(1, 0)}")
    if imported["ditolak"]:
        lines += ["", "## Blok ditolak saat impor", ""]
        lines += [f"- {src}: {path} ({why})" for src, path, why in imported["ditolak"]]
    flagged = {t: n for t, n in notes.items() if n and not t.startswith("__")}
    if flagged:
        lines += ["", "## Catatan penyaringan", ""]
        for topic, items in sorted(flagged.items()):
            lines += [f"- {topic}: {item}" for item in items]
    (dataset_dir / "laporan_dataset.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Bangun dataset LLM dari jawaban model bahasa.")
    parser.add_argument("--dataset-dir", default=str(DATASET_DIR))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--mode", choices=["normal", "template"], default="normal",
                        help="template: dataset hasil satu template, solusi mirip dijadikan positif")
    parser.add_argument("--verify-run", action="store_true",
                        help="Jalankan varian dan bandingkan output dengan sumber (butuh library terpasang)")
    args = parser.parse_args(argv)
    imported, pairs, notes = build(args.dataset_dir, args.seed, args.verify_run, args.mode)
    classes = _three_class(pairs)
    print(f"Blok kode: {imported['blok']} | disimpan: {imported['disimpan']} | ditolak: {len(imported['ditolak'])}")
    print(f"Pasangan: {len(pairs)} | Tidak Mirip {classes.get(0, 0)}, Mirip {classes.get(1, 0)}, "
          f"Sangat Mirip {classes.get(2, 0)}")
    print(f"Laporan: {Path(args.dataset_dir) / 'laporan_dataset.md'}")
    warnings = [] if args.mode == "template" else (notes.get("__peringatan__") or [])
    if args.mode == "template":
        print("Mode template: solusi mirip satu topik = Sangat Mirip (cakupan >= 80%) / Mirip, negatif = beda topik.")
    for warning in warnings:
        print(f"PERINGATAN: {warning}")
    if warnings:
        print("Dataset ini TIDAK disarankan untuk melatih model. Lihat laporan_dataset.md.")
        return 2
    return 0 if pairs else 1


if __name__ == "__main__":
    sys.exit(main())
