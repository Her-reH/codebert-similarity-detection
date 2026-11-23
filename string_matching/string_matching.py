"""Deteksi kemiripan source code Python dengan metode string matching (pembanding).

Program ini berdiri sendiri: tidak memakai CodeBERT, SVM, maupun modul lain di
proyek aplikasi. Hanya memakai pustaka bawaan Python.

Acuan metode: teknik berbasis teks (text-based) pada G. Lee et al. (2023),
"Review of Code Similarity and Plagiarism Detection Research Studies",
Applied Sciences 13(20), 11358, Bagian 3.2. Teknik berbasis teks memperlakukan kode
sebagai rangkaian string, membandingkannya per satuan string yang ditentukan, dan
mencari string cocok yang paling panjang dengan transformasi kode seminimal mungkin.
Langkah mengikuti contoh Ducasse et al. pada bagian yang sama: file dibaca, dibagi
per baris, spasi dan komentar dihapus, lalu baris-baris dicocokkan.

Alur:
  1. Preprocessing : hapus komentar (termasuk docstring), hapus semua spasi di tiap
                     baris, buang baris kosong. Satuan string = satu baris.
  2. Pasangan      : semua pasangan unik file .py/.ipynb di folder (7 file = 21 pasangan).
  3. Pencocokan    : difflib.SequenceMatcher pada daftar baris, yaitu mencari
                     rangkaian baris cocok terpanjang secara berulang.
  4. Similarity    : 2 x jumlah baris cocok / (jumlah baris A + jumlah baris B) x 100%.
  5. Kategori      : rentang yang sama dengan aplikasi
                       similarity >= 80%       -> Sangat Mirip
                       30% <= similarity < 80% -> Mirip
                       similarity < 30%        -> Tidak Mirip
  6. Evaluasi      : dibandingkan dengan labels.csv (file_a,file_b,label; pasangan yang
                     tidak tercantum dianggap Tidak Mirip).

Contoh:
    py string_matching/string_matching.py uji
    py string_matching/string_matching.py uji2 --ambang-sangat 80 --ambang-mirip 30
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import time
import tokenize
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path

LABEL_NAMES = {0: "Tidak Mirip", 1: "Mirip", 2: "Sangat Mirip"}
AMBANG_SANGAT_MIRIP = 80.0
AMBANG_MIRIP = 30.0
FOLDER_PROGRAM = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# 1. Preprocessing
# ---------------------------------------------------------------------------
def baca_file(path: Path) -> str:
    data = path.read_bytes()
    teks = None
    for encoding in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            teks = data.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    if teks is None:
        teks = data.decode("utf-8", errors="replace")
    if path.suffix.lower() == ".ipynb":
        return _kode_notebook(teks)
    return teks


def _kode_notebook(teks: str) -> str:
    """Ambil isi sel kode dari notebook (.ipynb, misalnya dari Google Colab).

    Sel markdown dilewati. Baris perintah notebook (%... dan !...) dibuang karena
    bukan kode Python. Sel digabung berurutan menjadi satu teks kode.
    """
    sel_kode = []
    for sel in json.loads(teks).get("cells", []):
        if sel.get("cell_type") != "code":
            continue
        isi = sel.get("source", "")
        isi = "".join(isi) if isinstance(isi, list) else str(isi)
        baris = [b for b in isi.split("\n") if not b.lstrip().startswith(("%", "!"))]
        sel_kode.append("\n".join(baris))
    return "\n\n".join(sel_kode)


def _hapus_komentar_docstring(kode: str) -> str:
    """Hapus komentar (#) dan docstring memakai tokenizer Python."""
    hasil = []
    sebelumnya = tokenize.INDENT
    baris_terakhir, kolom_terakhir = -1, 0
    for token in tokenize.generate_tokens(io.StringIO(kode).readline):
        jenis, teks = token.type, token.string
        (baris_mulai, kolom_mulai), (baris_akhir, kolom_akhir) = token.start, token.end
        if baris_mulai > baris_terakhir:
            kolom_terakhir = 0
        if kolom_mulai > kolom_terakhir:
            hasil.append(" " * (kolom_mulai - kolom_terakhir))
        if jenis == tokenize.COMMENT:
            pass
        elif jenis == tokenize.STRING and sebelumnya in (tokenize.INDENT, tokenize.NEWLINE,
                                                          tokenize.DEDENT, tokenize.NL):
            pass  # string yang berdiri sendiri sebagai statement = docstring
        else:
            hasil.append(teks)
        if jenis not in (tokenize.COMMENT, tokenize.NL):
            sebelumnya = jenis
        baris_terakhir, kolom_terakhir = baris_akhir, kolom_akhir
    return "".join(hasil)


def preprocessing(kode: str) -> list[str]:
    """Kembalikan daftar baris tanpa komentar, docstring, spasi, dan baris kosong."""
    kode = kode.replace("\r\n", "\n").replace("\r", "\n")
    try:
        kode = _hapus_komentar_docstring(kode)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        kode = re.sub(r"#.*", "", kode)  # cadangan bila kode tidak bisa di-tokenize
    baris = [re.sub(r"\s+", "", line) for line in kode.split("\n")]
    return [line for line in baris if line]


# ---------------------------------------------------------------------------
# 3-5. Pencocokan, similarity, dan kategori
# ---------------------------------------------------------------------------
def similarity(baris_a: list[str], baris_b: list[str]) -> float:
    """Persentase kemiripan: 2 x jumlah baris cocok / (baris A + baris B) x 100%."""
    if not baris_a and not baris_b:
        return 100.0
    return SequenceMatcher(None, baris_a, baris_b, autojunk=False).ratio() * 100.0


def kategori(nilai: float, ambang_sangat: float = AMBANG_SANGAT_MIRIP,
             ambang_mirip: float = AMBANG_MIRIP) -> int:
    if nilai >= ambang_sangat:
        return 2
    if nilai >= ambang_mirip:
        return 1
    return 0


# ---------------------------------------------------------------------------
# 6. Label dan evaluasi
# ---------------------------------------------------------------------------
def baca_label(path: Path, nama_file: list[str]) -> tuple[dict, int]:
    label = {}
    if path.is_file():
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            for nomor, row in enumerate(csv.DictReader(handle), start=2):
                a, b = row["file_a"].strip(), row["file_b"].strip()
                if a not in nama_file or b not in nama_file:
                    raise ValueError(f"labels.csv baris {nomor}: file {a} atau {b} tidak ada di folder.")
                label[frozenset((a, b))] = int(row["label"])
    semua = [frozenset(p) for p in combinations(sorted(nama_file), 2)]
    kosong = [p for p in semua if p not in label]
    for pasangan in kosong:
        label[pasangan] = 0
    return label, len(kosong)


def evaluasi(y_true: list[int], y_pred: list[int]) -> dict:
    kelas = [0, 1, 2]
    matriks = [[0, 0, 0] for _ in kelas]
    for t, p in zip(y_true, y_pred):
        matriks[t][p] += 1
    per_kelas = {}
    for k in kelas:
        tp = matriks[k][k]
        fp = sum(matriks[t][k] for t in kelas) - tp
        fn = sum(matriks[k]) - tp
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_kelas[k] = {"precision": precision, "recall": recall, "f1": f1, "jumlah": sum(matriks[k])}
    ada = [k for k in kelas if per_kelas[k]["jumlah"] > 0]
    return {
        "akurasi": sum(matriks[k][k] for k in kelas) / len(y_true) if y_true else 0.0,
        "f1_macro_3_kelas": sum(per_kelas[k]["f1"] for k in kelas) / len(kelas),
        "f1_macro_kelas_ada": sum(per_kelas[k]["f1"] for k in ada) / len(ada) if ada else 0.0,
        "per_kelas": per_kelas,
        "confusion_matrix": matriks,
    }


# ---------------------------------------------------------------------------
# Program utama
# ---------------------------------------------------------------------------
def jalankan(folder: Path, labels_csv: Path | None = None, ambang_sangat: float = AMBANG_SANGAT_MIRIP,
             ambang_mirip: float = AMBANG_MIRIP, output: Path | None = None) -> tuple[dict, list, Path]:
    folder = Path(folder)
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in {".py", ".ipynb"})
    if len(files) < 2:
        raise ValueError(f"Folder {folder} berisi kurang dari 2 file .py/.ipynb.")
    teks = {p.name: preprocessing(baca_file(p)) for p in files}
    label, tanpa_label = baca_label(Path(labels_csv) if labels_csv else folder / "labels.csv", list(teks))

    baris, y_true, y_pred = [], [], []
    for a, b in combinations(sorted(teks), 2):
        nilai = similarity(teks[a], teks[b])
        prediksi = kategori(nilai, ambang_sangat, ambang_mirip)
        aktual = label[frozenset((a, b))]
        baris.append({"file_a": a, "file_b": b, "similarity_persen": round(nilai, 2),
                      "prediksi": LABEL_NAMES[prediksi], "label_aktual": LABEL_NAMES[aktual],
                      "benar": prediksi == aktual})
        y_true.append(aktual)
        y_pred.append(prediksi)

    hasil = evaluasi(y_true, y_pred)
    hasil.update({"folder": str(folder.resolve()), "jumlah_file": len(files), "jumlah_pasangan": len(baris),
                  "pasangan_tanpa_label": tanpa_label,
                  "ambang": {"sangat_mirip": ambang_sangat, "mirip": ambang_mirip}})
    output = Path(output) if output else FOLDER_PROGRAM / "hasil" / folder.name
    output.mkdir(parents=True, exist_ok=True)
    with (output / "hasil_pasangan.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(baris[0]))
        writer.writeheader()
        writer.writerows(baris)
    (output / "ringkasan.md").write_text(_ringkasan(hasil, baris), encoding="utf-8")
    return hasil, baris, output


def _ringkasan(hasil: dict, baris: list) -> str:
    nama = Path(hasil["folder"]).name
    teks = [
        f"# String matching: folder {nama}", "",
        f"{hasil['jumlah_file']} file, {hasil['jumlah_pasangan']} pasangan "
        f"({hasil['pasangan_tanpa_label']} pasangan tanpa label dianggap Tidak Mirip).",
        f"Ambang: >= {hasil['ambang']['sangat_mirip']:.0f}% Sangat Mirip, "
        f">= {hasil['ambang']['mirip']:.0f}% Mirip, di bawahnya Tidak Mirip.", "",
        "| Metrik | Nilai |", "|---|---|",
        f"| Akurasi | {hasil['akurasi']:.4f} |",
        f"| F1-macro (kelas yang ada) | {hasil['f1_macro_kelas_ada']:.4f} |",
        f"| F1-macro (3 kelas) | {hasil['f1_macro_3_kelas']:.4f} |", "",
        "| Kelas | Precision | Recall | F1 | Jumlah data |", "|---|---|---|---|---|",
    ]
    for k, m in hasil["per_kelas"].items():
        teks.append(f"| {LABEL_NAMES[k]} | {m['precision']:.4f} | {m['recall']:.4f} | {m['f1']:.4f} | {m['jumlah']} |")
    teks += ["", "Confusion matrix (baris = aktual, kolom = prediksi: Tidak Mirip, Mirip, Sangat Mirip):",
             "", "```"] + [str(r) for r in hasil["confusion_matrix"]] + ["```", ""]
    salah = [r for r in baris if not r["benar"]]
    teks.append("Pasangan yang salah:" if salah else "Semua pasangan benar.")
    teks += [f"- {r['file_a']} vs {r['file_b']}: {r['similarity_persen']:.2f}%, prediksi {r['prediksi']}, "
             f"aktual {r['label_aktual']}" for r in salah]
    return "\n".join(teks) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Deteksi kemiripan source code dengan string matching.")
    parser.add_argument("folder", help="Folder berisi file .py dan labels.csv")
    parser.add_argument("--labels", default=None, help="Default: <folder>/labels.csv")
    parser.add_argument("--ambang-sangat", type=float, default=AMBANG_SANGAT_MIRIP)
    parser.add_argument("--ambang-mirip", type=float, default=AMBANG_MIRIP)
    parser.add_argument("--output", default=None, help="Default: string_matching/hasil/<folder>")
    args = parser.parse_args(argv)
    if not args.ambang_mirip < args.ambang_sangat:
        parser.error("--ambang-mirip harus lebih kecil dari --ambang-sangat")
    mulai = time.time()
    hasil, baris, output = jalankan(args.folder, args.labels, args.ambang_sangat, args.ambang_mirip, args.output)
    lebar = max(len(f"{r['file_a']} vs {r['file_b']}") for r in baris)
    for r in baris:
        tanda = "benar" if r["benar"] else "SALAH"
        print(f"{r['file_a']} vs {r['file_b']}".ljust(lebar)
              + f"  {r['similarity_persen']:6.2f}%  {r['prediksi']:<12} (aktual {r['label_aktual']}, {tanda})")
    print()
    print(f"Akurasi                  : {hasil['akurasi']:.4f}")
    print(f"F1-macro (kelas yang ada): {hasil['f1_macro_kelas_ada']:.4f}")
    print(f"F1-macro (3 kelas)       : {hasil['f1_macro_3_kelas']:.4f}")
    print(f"Waktu                    : {time.time() - mulai:.1f} detik")
    print(f"Hasil                    : {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
