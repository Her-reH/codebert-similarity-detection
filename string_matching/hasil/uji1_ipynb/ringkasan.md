# String matching: folder uji1_ipynb

10 file, 45 pasangan (42 pasangan tanpa label dianggap Tidak Mirip).
Ambang: >= 80% Sangat Mirip, >= 30% Mirip, di bawahnya Tidak Mirip.

| Metrik | Nilai |
|---|---|
| Akurasi | 0.9556 |
| F1-macro (kelas yang ada) | 0.5516 |
| F1-macro (3 kelas) | 0.5516 |

| Kelas | Precision | Recall | F1 | Jumlah data |
|---|---|---|---|---|
| Tidak Mirip | 0.9767 | 1.0000 | 0.9882 | 42 |
| Mirip | 0.5000 | 1.0000 | 0.6667 | 1 |
| Sangat Mirip | 0.0000 | 0.0000 | 0.0000 | 2 |

Confusion matrix (baris = aktual, kolom = prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[42, 0, 0]
[0, 1, 0]
[1, 1, 0]
```

Pasangan yang salah:
- mhs_01.py vs mhs_08.ipynb: 16.00%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_03.py vs mhs_09.py: 71.64%, prediksi Mirip, aktual Sangat Mirip
