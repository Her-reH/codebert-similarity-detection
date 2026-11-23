# String matching: folder uji6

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
- mhs_01.py vs mhs_02.py: 25.00%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_01.py vs mhs_20.py: 31.25%, prediksi Mirip, aktual Tidak Mirip
- mhs_03.py vs mhs_17.py: 22.22%, prediksi Tidak Mirip, aktual Mirip
- mhs_03.py vs mhs_35.py: 30.43%, prediksi Mirip, aktual Tidak Mirip
- mhs_05.py vs mhs_32.py: 12.12%, prediksi Tidak Mirip, aktual Sangat Mirip
- mhs_06.py vs mhs_13.py: 5.71%, prediksi Tidak Mirip, aktual Mirip
- mhs_07.py vs mhs_24.py: 38.10%, prediksi Mirip, aktual Sangat Mirip
- mhs_08.py vs mhs_12.py: 16.00%, prediksi Tidak Mirip, aktual Mirip
- mhs_08.py vs mhs_18.py: 16.00%, prediksi Tidak Mirip, aktual Mirip
- mhs_10.py vs mhs_26.py: 34.38%, prediksi Mirip, aktual Sangat Mirip
- mhs_11.py vs mhs_14.py: 38.46%, prediksi Mirip, aktual Tidak Mirip
- mhs_11.py vs mhs_15.py: 43.90%, prediksi Mirip, aktual Sangat Mirip
- mhs_12.py vs mhs_18.py: 33.33%, prediksi Mirip, aktual Sangat Mirip
- mhs_19.py vs mhs_34.py: 21.62%, prediksi Tidak Mirip, aktual Mirip
- mhs_21.py vs mhs_23.py: 31.11%, prediksi Mirip, aktual Sangat Mirip
