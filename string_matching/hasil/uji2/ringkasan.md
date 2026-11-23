# String matching: folder uji2

10 file, 45 pasangan (42 pasangan tanpa label dianggap Tidak Mirip).
Ambang: >= 80% Sangat Mirip, >= 30% Mirip, di bawahnya Tidak Mirip.

| Metrik | Nilai |
|---|---|
| Akurasi | 0.9778 |
| F1-macro (kelas yang ada) | 0.6627 |
| F1-macro (3 kelas) | 0.6627 |

| Kelas | Precision | Recall | F1 | Jumlah data |
|---|---|---|---|---|
| Tidak Mirip | 0.9767 | 1.0000 | 0.9882 | 42 |
| Mirip | 1.0000 | 1.0000 | 1.0000 | 2 |
| Sangat Mirip | 0.0000 | 0.0000 | 0.0000 | 1 |

Confusion matrix (baris = aktual, kolom = prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[42, 0, 0]
[0, 2, 0]
[1, 0, 0]
```

Pasangan yang salah:
- mhs_02.py vs mhs_08.py: 22.22%, prediksi Tidak Mirip, aktual Sangat Mirip
