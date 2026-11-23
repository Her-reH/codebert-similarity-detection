# String matching: folder uji5

35 file, 595 pasangan (583 pasangan tanpa label dianggap Tidak Mirip).
Ambang: >= 80% Sangat Mirip, >= 30% Mirip, di bawahnya Tidak Mirip.

| Metrik | Nilai |
|---|---|
| Akurasi | 0.9748 |
| F1-macro (kelas yang ada) | 0.3305 |
| F1-macro (3 kelas) | 0.3305 |

| Kelas | Precision | Recall | F1 | Jumlah data |
|---|---|---|---|---|
| Tidak Mirip | 0.9881 | 0.9949 | 0.9915 | 583 |
| Mirip | 0.0000 | 0.0000 | 0.0000 | 5 |
| Sangat Mirip | 0.0000 | 0.0000 | 0.0000 | 7 |

Confusion matrix (baris = aktual, kolom = prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[580, 3, 0]
[5, 0, 0]
[2, 5, 0]
```

Pasangan yang salah:
- mhs_01.py vs mhs_07.py: 33.33%, prediksi Mirip, aktual Sangat Mirip
- mhs_03.py vs mhs_29.py: 25.00%, prediksi Tidak Mirip, aktual Mirip
- mhs_04.py vs mhs_18.py: 44.44%, prediksi Mirip, aktual Sangat Mirip
- mhs_06.py vs mhs_20.py: 40.00%, prediksi Mirip, aktual Sangat Mirip
- mhs_08.py vs mhs_33.py: 32.14%, prediksi Mirip, aktual Tidak Mirip
- mhs_09.py vs mhs_14.py: 28.57%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_12.py vs mhs_33.py: 24.49%, prediksi Tidak Mirip, aktual Mirip
- mhs_15.py vs mhs_28.py: 30.30%, prediksi Mirip, aktual Tidak Mirip
- mhs_15.py vs mhs_32.py: 17.14%, prediksi Tidak Mirip, aktual Mirip
- mhs_18.py vs mhs_34.py: 30.43%, prediksi Mirip, aktual Tidak Mirip
- mhs_19.py vs mhs_26.py: 42.31%, prediksi Mirip, aktual Sangat Mirip
- mhs_22.py vs mhs_23.py: 23.53%, prediksi Tidak Mirip, aktual Mirip
- mhs_22.py vs mhs_31.py: 23.53%, prediksi Tidak Mirip, aktual Mirip
- mhs_23.py vs mhs_31.py: 31.25%, prediksi Mirip, aktual Sangat Mirip
- mhs_27.py vs mhs_30.py: 18.52%, prediksi Tidak Mirip, aktual Sangat Mirip
