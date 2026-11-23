"""Pembangkit benchmark kemiripan dengan transformasi terkontrol dan terdokumentasi.

Setiap file dasar (solusi independen untuk soal yang sama) diturunkan menjadi
beberapa varian. Level transformasi mengikuti skema dataset latih
(hf_levels, mengacu Faidhi & Robinson):

  v0  asli                                          level 0
  v1  L1 format + L2 ganti nama identifier          level 2  -> Sangat Mirip
  v2  L1 format + L3 tambah/ubah komentar           level 3  -> Sangat Mirip
  v3  L4 ubah urutan statement + sintaks kecil      level 4  -> Mirip
      (urutan import, perbandingan dicerminkan, x = x + y -> x += y)
  v4  L5/L6 restrukturisasi: ganti nama + bungkus   level 6  -> Mirip
      bagian akhir ke fungsi + ubah urutan + ubah ekspresi logika

Label pasangan (sama dengan aturan "highest level" pada data latih):
  * beda file dasar                       -> 0 Tidak Mirip
  * satu file dasar, level maks <= 3      -> 2 Sangat Mirip
  * satu file dasar, level maks 4 sampai 6 -> 1 Mirip

Semua transformasi mempertahankan perilaku program. Dengan --verify-run setiap
varian dijalankan dan output-nya dibandingkan dengan file dasar.

Contoh:
    python scripts/generate_benchmark.py --output uji2 --verify-run
"""
from __future__ import annotations

import argparse
import ast
import builtins
import csv
import io
import keyword
import random
import subprocess
import sys
import tokenize
from itertools import combinations
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BASES = ["mhs_01.py", "mhs_03.py", "mhs_04.py", "mhs_05.py", "mhs_06.py", "mhs_07.py"]

VARIANTS = [
    ("v0", 0, ()),
    ("v1", 2, ("format", "rename")),
    ("v2", 3, ("format", "comments")),
    ("v3", 4, ("import_order", "swap_statements", "minor_syntax")),
    ("v4", 6, ("rename", "wrap_tail", "swap_statements", "logic", "comments")),
]
TRANSFORM_NAMES = {
    "format": "L1 format (spasi, baris kosong)",
    "rename": "L2 ganti nama identifier",
    "comments": "L3 tambah komentar",
    "import_order": "L4 urutan/pemecahan import",
    "swap_statements": "L4 tukar urutan statement independen",
    "minor_syntax": "L4 sintaks kecil (perbandingan dicerminkan, +=)",
    "wrap_tail": "L5 bungkus bagian akhir ke fungsi",
    "logic": "L6 ubah ekspresi logika",
}

NAME_HEADS = ["data", "tabel", "daftar", "hasil", "skor", "nilai", "jumlah", "fitur", "kelas",
              "berkas", "kumpulan", "rekap", "bobot", "prediksi", "uji", "latih", "angka", "info"]
NAME_TAILS = ["utama", "akhir", "mhs", "set", "proses", "baru", "olah", "temp", "final", "inti"]
COMMENTS = [
    "# siapkan data", "# proses data mahasiswa", "# hitung nilai", "# bagian pelatihan model",
    "# evaluasi hasil", "# tampilkan informasi", "# langkah berikutnya", "# simpan hasil sementara",
    "# cek hasil", "# ringkasan", "# konfigurasi awal", "# pembagian data",
]


# ---------------------------------------------------------------------------
# Utilitas posisi
# ---------------------------------------------------------------------------

def _line_starts(source):
    starts, total = [0], 0
    for line in source.splitlines(keepends=True):
        total += len(line)
        starts.append(total)
    return starts


def _offset(source, starts, lineno, col_bytes):
    line_text = source[starts[lineno - 1]:starts[lineno]]
    return starts[lineno - 1] + len(line_text.encode("utf-8")[:col_bytes].decode("utf-8", "ignore"))


def _span(source, starts, node):
    return (_offset(source, starts, node.lineno, node.col_offset),
            _offset(source, starts, node.end_lineno, node.end_col_offset))


def _apply_replacements(source, replacements):
    """replacements: list (start, end, text), tidak boleh tumpang tindih."""
    chosen, last_end = [], -1
    for start, end, text in sorted(replacements):
        if start >= last_end:
            chosen.append((start, end, text))
            last_end = end
    for start, end, text in reversed(chosen):
        source = source[:start] + text + source[end:]
    return source, len(chosen)


# ---------------------------------------------------------------------------
# Segmen statement top-level
# ---------------------------------------------------------------------------

def _segments(source):
    tree = ast.parse(source)
    lines = source.splitlines(keepends=True)
    body = tree.body
    if not body:
        return lines, [], [], tree
    starts = []
    for node in body:
        first = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
        starts.append(first)
    segs, gaps = [], []
    for i, node in enumerate(body):
        segs.append(lines[starts[i] - 1:node.end_lineno])
        next_start = starts[i + 1] if i + 1 < len(body) else len(lines) + 1
        gaps.append(lines[node.end_lineno:next_start - 1])
    prefix = lines[:starts[0] - 1]
    return prefix, segs, gaps, tree


def _join(prefix, segs, gaps):
    out = list(prefix)
    for seg, gap in zip(segs, gaps):
        out += seg + gap
    text = "".join(out)
    return text if text.endswith("\n") else text + "\n"


def _shares_line(tree):
    lines = [(n.lineno, n.end_lineno) for n in tree.body]
    return any(lines[i][1] >= lines[i + 1][0] for i in range(len(lines) - 1))


# ---------------------------------------------------------------------------
# Transformasi
# ---------------------------------------------------------------------------

def _effects(node):
    """Nama yang dibaca/ditulis; pemanggilan dianggap menulis objek dasarnya (konservatif)."""
    reads, writes = set(), set()
    for sub in ast.walk(node):
        if isinstance(sub, ast.Name):
            (writes if isinstance(sub.ctx, (ast.Store, ast.Del)) else reads).add(sub.id)
        base = None
        if isinstance(sub, ast.Call):
            base = sub.func
        elif isinstance(sub, (ast.Attribute, ast.Subscript)) and isinstance(sub.ctx, (ast.Store, ast.Del)):
            base = sub
        while isinstance(base, (ast.Attribute, ast.Subscript, ast.Call)):
            base = base.func if isinstance(base, ast.Call) else base.value
        if isinstance(base, ast.Name):
            writes.add(base.id)
    return reads, writes


SIMPLE = (ast.Assign, ast.AugAssign, ast.AnnAssign, ast.Expr)


def t_swap_statements(source, rng, max_swaps=3):
    prefix, segs, gaps, tree = _segments(source)
    if _shares_line(tree):
        return source, 0
    nodes = list(tree.body)
    candidates = []
    for i in range(len(nodes) - 1):
        a, b = nodes[i], nodes[i + 1]
        if not (isinstance(a, SIMPLE) and isinstance(b, SIMPLE)):
            continue
        ra, wa = _effects(a)
        rb, wb = _effects(b)
        if wa & (rb | wb) or wb & ra:
            continue
        candidates.append(i)
    rng.shuffle(candidates)
    used, done = set(), 0
    for i in candidates:
        if done >= max_swaps or i in used or i + 1 in used:
            continue
        segs[i], segs[i + 1] = segs[i + 1], segs[i]
        used.update({i, i + 1})
        done += 1
    return _join(prefix, segs, gaps), done


def t_import_order(source, rng):
    prefix, segs, gaps, tree = _segments(source)
    count = 0
    while count < len(tree.body) and isinstance(tree.body[count], (ast.Import, ast.ImportFrom)):
        count += 1
    if count < 2 and not (count == 1 and isinstance(tree.body[0], ast.ImportFrom) and len(tree.body[0].names) > 1):
        return source, 0
    lines = []
    for node in tree.body[:count]:
        for alias in node.names:
            name = alias.name + (f" as {alias.asname}" if alias.asname else "")
            if isinstance(node, ast.ImportFrom):
                lines.append(f"from {'.' * node.level}{node.module or ''} import {name}\n")
            else:
                lines.append(f"import {name}\n")
    original = lines[:]
    while lines == original and len(lines) > 1:
        rng.shuffle(lines)
    new_segs = [lines] + segs[count:]
    new_gaps = [["\n"]] + gaps[count:]
    return _join(prefix, new_segs, new_gaps), 1


_MIRROR = {ast.Lt: ">", ast.Gt: "<", ast.LtE: ">=", ast.GtE: "<=", ast.Eq: "==", ast.NotEq: "!="}


def t_minor_syntax(source, rng):
    """Cerminkan perbandingan sederhana dan ubah x = x + y menjadi x += y."""
    tree = ast.parse(source)
    starts = _line_starts(source)
    reps = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Compare) and len(node.ops) == 1 and type(node.ops[0]) in _MIRROR
                and node.lineno == node.end_lineno):
            left = ast.get_source_segment(source, node.left)
            right = ast.get_source_segment(source, node.comparators[0])
            if left and right:
                start, end = _span(source, starts, node)
                reps.append((start, end, f"{right} {_MIRROR[type(node.ops[0])]} {left}"))
        if (isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
                and isinstance(node.value, ast.BinOp) and isinstance(node.value.left, ast.Name)
                and node.value.left.id == node.targets[0].id
                and isinstance(node.value.op, (ast.Add, ast.Sub, ast.Mult))):
            op = {ast.Add: "+=", ast.Sub: "-=", ast.Mult: "*="}[type(node.value.op)]
            right = ast.get_source_segment(source, node.value.right)
            if right:
                start, end = _span(source, starts, node)
                reps.append((start, end, f"{node.targets[0].id} {op} {right}"))
    return _apply_replacements(source, reps)


def t_logic(source, rng):
    """L6: ubah bentuk ekspresi logika tanpa mengubah hasil."""
    source, mirrored = t_minor_syntax(source, rng)
    tree = ast.parse(source)
    starts = _line_starts(source)
    reps = []
    for node in ast.walk(tree):
        # (A) & (B) -> (B) & (A) untuk mask pandas/numpy
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.BitAnd, ast.BitOr)):
            left_span = _span(source, starts, node.left)
            right_span = _span(source, starts, node.right)
            whole = _span(source, starts, node)
            text = source[whole[0]:whole[1]]
            left = source[left_span[0]:left_span[1]]
            right = source[right_span[0]:right_span[1]]
            # pertahankan tanda kurung yang membungkus operand
            if text.startswith("(") and not left.startswith("("):
                left_span = (left_span[0] - 1, left_span[1] + 1)
                left = source[left_span[0]:left_span[1]]
            if text.rstrip().endswith(")") and not right.startswith("("):
                right_span = (right_span[0] - 1, right_span[1] + 1)
                right = source[right_span[0]:right_span[1]]
            if left.startswith("(") and right.startswith("("):
                op = "&" if isinstance(node.op, ast.BitAnd) else "|"
                middle = source[left_span[1]:right_span[0]]
                reps.append((left_span[0], right_span[1], right + middle.replace(op, op) + left))
        # x >= c  ->  not (x < c) hanya bila operand skalar sederhana
        if (isinstance(node, ast.If) and isinstance(node.test, ast.Compare) and len(node.test.ops) == 1
                and isinstance(node.test.ops[0], (ast.GtE, ast.LtE)) and node.test.lineno == node.test.end_lineno):
            left = ast.get_source_segment(source, node.test.left)
            right = ast.get_source_segment(source, node.test.comparators[0])
            inverse = "<" if isinstance(node.test.ops[0], ast.GtE) else ">"
            start, end = _span(source, starts, node.test)
            reps.append((start, end, f"not ({left} {inverse} {right})"))
    source, changed = _apply_replacements(source, reps)
    return source, mirrored + changed


def t_wrap_tail(source, rng, fraction=0.6):
    prefix, segs, gaps, tree = _segments(source)
    nodes = tree.body
    if len(nodes) < 6 or _shares_line(tree):
        return source, 0
    cut = max(1, int(len(nodes) * fraction))
    while cut < len(nodes) and not isinstance(nodes[cut], SIMPLE):
        cut += 1
    tail = nodes[cut:]
    if len(tail) < 3 or any(isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom,
                                           ast.AsyncFunctionDef, ast.Global)) for n in tail):
        return source, 0
    for n in tail:
        for sub in ast.walk(n):
            if isinstance(sub, ast.Constant) and isinstance(sub.value, str) and sub.lineno != sub.end_lineno:
                return source, 0
    stored = sorted({sub.id for n in tail for sub in ast.walk(n)
                     if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store)})
    name = rng.choice(["tampilkan_hasil", "ringkasan_evaluasi", "laporan_akhir", "cetak_rekap"])
    body = []
    if stored:
        body.append(f"    global {', '.join(stored)}\n")
    for seg, gap in zip(segs[cut:], gaps[cut:]):
        body += [("    " + line) if line.strip() else line for line in seg + gap]
    while body and not body[-1].strip():
        body.pop()
    new_segs = segs[:cut] + [[f"def {name}():\n"] + body + ["\n"], [f"{name}()\n"]]
    new_gaps = gaps[:cut - 1] + [gaps[cut - 1] or ["\n"], ["\n"], []]
    return _join(prefix, new_segs, new_gaps), 1


def _renamable(source):
    tree = ast.parse(source)
    imported, names = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                imported.add((alias.asname or alias.name).split(".")[0])
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            names.add(node.name)
            names.update(arg.arg for arg in node.args.args)
    protected = imported | set(dir(builtins)) | set(keyword.kwlist) | {"_"}
    return sorted(names - protected)


def t_rename(source, rng):
    names = _renamable(source)
    if not names:
        return source, 0
    existing = set(tok.string for tok in tokenize.generate_tokens(io.StringIO(source).readline)
                   if tok.type == tokenize.NAME)
    pool = [f"{h}_{t}" for h in NAME_HEADS for t in NAME_TAILS]
    rng.shuffle(pool)
    mapping = {}
    for name in names:
        while pool and (pool[-1] in existing or pool[-1] in mapping.values()):
            pool.pop()
        mapping[name] = pool.pop() if pool else f"{name}_v"
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    starts = _line_starts(source)
    reps, depth = [], 0
    for index, tok in enumerate(tokens):
        if tok.type == tokenize.OP and tok.string in "([{":
            depth += 1
        elif tok.type == tokenize.OP and tok.string in ")]}":
            depth -= 1
        if tok.type != tokenize.NAME or tok.string not in mapping:
            continue
        prev = tokens[index - 1].string if index else ""
        nxt = tokens[index + 1].string if index + 1 < len(tokens) else ""
        if prev == ".":
            continue
        if nxt == "=" and depth > 0 and prev in ("(", ","):
            continue  # keyword argument
        start = starts[tok.start[0] - 1] + tok.start[1]
        reps.append((start, start + len(tok.string), mapping[tok.string]))
    source, count = _apply_replacements(source, reps)
    return source, count


def t_format(source, rng):
    """L1: ubah baris kosong dan spasi di sekitar '=' / ',' tanpa mengubah token."""
    tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    starts = _line_starts(source)
    reps = []
    for tok in tokens:
        if tok.type == tokenize.OP and tok.string == "," and rng.random() < 0.3:
            after = starts[tok.end[0] - 1] + tok.end[1]
            if source[after:after + 1] == " ":
                reps.append((after, after + 1, "  "))
    source, _ = _apply_replacements(source, reps)
    prefix, segs, gaps, _tree = _segments(source)
    new_gaps = []
    for gap in gaps:
        if gap and all(not line.strip() for line in gap):
            new_gaps.append([] if rng.random() < 0.4 else (["\n", "\n"] if rng.random() < 0.3 else gap))
        else:
            new_gaps.append(gap)
    return _join(prefix, segs, new_gaps), 1


def t_comments(source, rng, rate=0.35):
    prefix, segs, gaps, tree = _segments(source)
    new_segs = []
    for node, seg in zip(tree.body, segs):
        if rng.random() < rate:
            indent = " " * node.col_offset
            seg = [f"{indent}{rng.choice(COMMENTS)}\n"] + seg
        new_segs.append(seg)
    return _join(prefix, new_segs, gaps), 1


TRANSFORMS = {
    "format": t_format, "rename": t_rename, "comments": t_comments,
    "import_order": t_import_order, "swap_statements": t_swap_statements,
    "minor_syntax": t_minor_syntax, "wrap_tail": t_wrap_tail, "logic": t_logic,
}
# Transformasi berbasis posisi dijalankan sebelum rename/format/komentar.
ORDER = ["import_order", "swap_statements", "minor_syntax", "logic", "wrap_tail", "rename", "format", "comments"]


# ---------------------------------------------------------------------------
# Serangan penyamaran tambahan (dipakai audit robustness, bukan benchmark uji2)
# ---------------------------------------------------------------------------

def t_dead_code(source, rng, every=4):
    """Sisipkan statement/fungsi mati yang tidak memengaruhi hasil."""
    prefix, segs, gaps, tree = _segments(source)
    snippets = [
        ["_cadangan_{n} = {k}\n"],
        ["def _bantu_{n}(nilai=None):\n", "    return nilai\n"],
        ["if False:\n", "    print('debug {n}')\n"],
        ["_log_{n} = []\n", "_log_{n}.append({k})\n"],
    ]
    new_segs, new_gaps, count = [], [], 0
    for index, (node, seg, gap) in enumerate(zip(tree.body, segs, gaps)):
        new_segs.append(seg)
        new_gaps.append(gap)
        if index and index % every == 0 and not isinstance(node, (ast.Import, ast.ImportFrom)):
            template = rng.choice(snippets)
            n, k = rng.randint(1, 999), rng.randint(0, 99)
            new_segs.append([line.format(n=n, k=k) for line in template])
            new_gaps.append(["\n"])
            count += 1
    return _join(prefix, new_segs, new_gaps), count


PRINT_WORDS = ["Informasi", "Hasil", "Keluaran", "Laporan", "Ringkasan", "Data", "Nilai",
               "Output", "Status", "Rekap", "Cek", "Total"]


def t_change_strings(source, rng):
    """Ubah teks string yang dicetak (pesan print), tanpa mengubah kunci data."""
    tree = ast.parse(source)
    starts = _line_starts(source)
    reps = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
            for arg in node.args:
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and arg.lineno == arg.end_lineno:
                    start, end = _span(source, starts, arg)
                    original = source[start:end]
                    quote = '"' if original.endswith('"') else "'"
                    prefix_nl = "\\n" if arg.value.startswith("\n") else ""
                    words = " ".join(rng.sample(PRINT_WORDS, 2))
                    reps.append((start, end, f"{quote}{prefix_nl}{words}:{quote}"))
    return _apply_replacements(source, reps)


def t_debug_prints(source, rng, every=5):
    """Sisipkan print tambahan berisi variabel yang sudah ada."""
    prefix, segs, gaps, tree = _segments(source)
    defined, new_segs, new_gaps, count = [], [], [], 0
    for index, (node, seg, gap) in enumerate(zip(tree.body, segs, gaps)):
        new_segs.append(seg)
        new_gaps.append(gap)
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            defined.append(node.targets[0].id)
        if defined and index % every == 0 and index:
            name = rng.choice(defined)
            new_segs.append([f"print('cek {name}:', type({name}).__name__)\n"])
            new_gaps.append([])
            count += 1
    return _join(prefix, new_segs, new_gaps), count


TRANSFORMS.update({"dead_code": t_dead_code, "change_strings": t_change_strings,
                   "debug_prints": t_debug_prints})
TRANSFORM_NAMES.update({"dead_code": "Sisip kode mati", "change_strings": "Ubah teks pesan print",
                        "debug_prints": "Sisip print tambahan"})
ORDER[:] = ["import_order", "swap_statements", "minor_syntax", "logic", "wrap_tail",
            "dead_code", "debug_prints", "change_strings", "rename", "format", "comments"]


def make_variant(source, transforms, seed):
    rng = random.Random(seed)
    applied = []
    for name in ORDER:
        if name not in transforms:
            continue
        source, changed = TRANSFORMS[name](source, rng)
        ast.parse(source)  # wajib tetap valid
        if changed:
            applied.append(name)
    return source, applied


def pair_label(info_a, info_b):
    if info_a["base"] != info_b["base"]:
        return 0
    return 2 if max(info_a["level"], info_b["level"]) <= 3 else 1


def _run(path, timeout=120):
    import os

    # Salin seluruh environment: di Windows, Python gagal start tanpa SYSTEMROOT dkk.
    env = dict(os.environ, PYTHONHASHSEED="0", MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
    result = subprocess.run([sys.executable, "-I", path.name], cwd=path.parent, capture_output=True,
                            timeout=timeout, env=env)
    stdout = result.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n")
    return result.returncode, stdout


def generate(bases, output, seed=42, verify_run=False):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for old in output.glob("mhs_*.py"):
        old.unlink()
    rng = random.Random(seed)
    records = []
    for base_index, base_path in enumerate(bases, start=1):
        base_path = Path(base_path)
        source = base_path.read_text(encoding="utf-8")
        for variant, level, transforms in VARIANTS:
            text, applied = make_variant(source, transforms, seed * 1000 + base_index * 10 + int(variant[1]))
            missing = [t for t in transforms if t not in applied]
            records.append({"base": f"B{base_index}", "base_file": base_path.name, "variant": variant,
                            "level": level, "text": text, "applied": applied, "missing": missing})
    order = list(range(len(records)))
    rng.shuffle(order)  # nama file diacak agar pasangan sejenis tidak berurutan
    for number, index in enumerate(order, start=1):
        records[index]["file"] = f"mhs_{number:02d}.py"
        (output / records[index]["file"]).write_text(records[index]["text"], encoding="utf-8")

    base_outputs = {}
    if verify_run:
        for record in records:
            if record["variant"] == "v0":
                code, stdout = _run(output / record["file"])
                base_outputs[record["base"]] = (code, stdout)
    for record in records:
        record["behavior_same"] = ""
        if verify_run:
            code, stdout = _run(output / record["file"])
            base_code, base_stdout = base_outputs[record["base"]]
            record["behavior_same"] = bool(code == 0 and base_code == 0 and stdout == base_stdout)

    by_file = {r["file"]: r for r in records}
    with (output / "labels.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["file_a", "file_b", "label"])
        for a, b in combinations(sorted(by_file), 2):
            label = pair_label(by_file[a], by_file[b])
            if label:
                writer.writerow([a, b, label])
    with (output / "transformasi.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["file", "kelompok_dasar", "file_dasar", "varian", "level",
                         "transformasi", "transformasi_tidak_berlaku", "perilaku_sama_dengan_dasar"])
        for record in sorted(records, key=lambda r: r["file"]):
            writer.writerow([record["file"], record["base"], record["base_file"], record["variant"],
                             record["level"], "; ".join(TRANSFORM_NAMES[t] for t in record["applied"]) or "-",
                             "; ".join(record["missing"]) or "-", record["behavior_same"]])
    return records


def main(argv=None):
    parser = argparse.ArgumentParser(description="Bangkitkan benchmark kemiripan terkontrol.")
    parser.add_argument("--bases", nargs="*", default=None,
                        help="File dasar (solusi independen). Default: 6 file independen di uji1.")
    parser.add_argument("--output", default=str(PROJECT_ROOT / "uji2"))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--verify-run", action="store_true",
                        help="Jalankan setiap varian dan bandingkan output dengan file dasar.")
    args = parser.parse_args(argv)
    bases = args.bases or [str(PROJECT_ROOT / "uji1" / name) for name in DEFAULT_BASES]
    records = generate(bases, args.output, args.seed, args.verify_run)
    labels = {0: 0, 1: 0, 2: 0}
    by_file = sorted(records, key=lambda r: r["file"])
    for a, b in combinations(by_file, 2):
        labels[pair_label(a, b)] += 1
    print(f"File: {len(records)} | pasangan: {sum(labels.values())} | "
          f"Tidak Mirip={labels[0]}, Mirip={labels[1]}, Sangat Mirip={labels[2]}")
    missing = [r for r in records if r["missing"]]
    for r in missing:
        print(f"  catatan: {r['file']} ({r['base_file']} {r['variant']}) tidak bisa menerapkan {r['missing']}")
    if args.verify_run:
        bad = [r for r in records if r["behavior_same"] is not True]
        print("Verifikasi perilaku: " + ("semua varian identik dengan dasar" if not bad else
                                         f"{len(bad)} varian berbeda: {[r['file'] for r in bad]}"))
        return 1 if bad else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
