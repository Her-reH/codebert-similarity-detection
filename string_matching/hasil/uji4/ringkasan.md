# String matching: folder uji4

35 file, 595 pasangan (583 pasangan tanpa label dianggap Tidak Mirip).
Ambang: >= 80% Sangat Mirip, >= 30% Mirip, di bawahnya Tidak Mirip.

| Metrik | Nilai |
|---|---|
| Akurasi | 0.9798 |
| F1-macro (kelas yang ada) | 0.3302 |
| F1-macro (3 kelas) | 0.3302 |

| Kelas | Precision | Recall | F1 | Jumlah data |
|---|---|---|---|---|
| Tidak Mirip | 0.9815 | 1.0000 | 0.9907 | 583 |
| Mirip | 0.0000 | 0.0000 | 0.0000 | 5 |
| Sangat Mirip | 0.0000 | 0.0000 | 0.0000 | 7 |

Confusion matrix (baris = aktual, kolom = prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[583, 0, 0]
[5, 0, 0]
[6, 1, 0]
```

Pasangan yang salah:
- mhs_01.py vs mhs_05.py: 27.78%, prediksi Tidak Mirip, aktual Mirip
- mhs_01.py vs mhs_21.py: 27.78%, prediksi Tidak Mirip, aktual Mirip
- mhs_02.py vs mhs_04.py: 28.57%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_03.py vs mhs_33.py: 28.57%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_05.py vs mhs_21.py: 40.00%, prediksi Mirip, aktual Sangat Mirip
- mhs_08.py vs mhs_10.py: 12.12%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_11.py vs mhs_20.py: 18.18%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_12.py vs mhs_27.py: 29.41%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_13.py vs mhs_19.py: 15.38%, prediksi Tidak Mirip, aktual Mirip
- mhs_14.py vs mhs_23.py: 14.81%, prediksi Tidak Mirip, aktual Mirip
- mhs_25.py vs mhs_35.py: 8.00%, prediksi Tidak Mirip, aktual Mirip
- mhs_31.py vs mhs_34.py: 14.29%, prediksi Tidak Mirip, aktual Sangat Mirip
