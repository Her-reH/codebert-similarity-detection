# String matching: folder uji

7 file, 21 pasangan (19 pasangan tanpa label dianggap Tidak Mirip).
Ambang: >= 80% Sangat Mirip, >= 30% Mirip, di bawahnya Tidak Mirip.

| Metrik | Nilai |
|---|---|
| Akurasi | 0.9048 |
| F1-macro (kelas yang ada) | 0.3248 |
| F1-macro (3 kelas) | 0.3248 |

| Kelas | Precision | Recall | F1 | Jumlah data |
|---|---|---|---|---|
| Tidak Mirip | 0.9500 | 1.0000 | 0.9744 | 19 |
| Mirip | 0.0000 | 0.0000 | 0.0000 | 1 |
| Sangat Mirip | 0.0000 | 0.0000 | 0.0000 | 1 |

Confusion matrix (baris = aktual, kolom = prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[19, 0, 0]
[1, 0, 0]
[0, 1, 0]
```

Pasangan yang salah:
- mhs_01.py vs mhs_02.py: 75.00%, prediksi Mirip, aktual Sangat Mirip
- mhs_03.py vs mhs_04.py: 24.11%, prediksi Tidak Mirip, aktual Mirip
