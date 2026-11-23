# Benchmark uji6

35 file, 595 pasangan (583 pasangan tanpa label dianggap Tidak Mirip).

| Metode | Akurasi | F1 macro (kelas yang ada) | F1 macro (3 kelas) |
|---|---|---|---|
| CodeBERT + SVM | 0.8891 | 0.5507 | 0.5507 |

Confusion matrix CodeBERT + SVM (baris aktual, kolom prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[522, 61, 0]
[1, 4, 0]
[0, 4, 3]
```

Pasangan yang salah diprediksi:
- mhs_01.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_02.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_03.py vs mhs_14.py: aktual Tidak Mirip, prediksi Mirip
- mhs_03.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_03.py vs mhs_27.py: aktual Tidak Mirip, prediksi Mirip
- mhs_03.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_04.py vs mhs_06.py: aktual Tidak Mirip, prediksi Mirip
- mhs_04.py vs mhs_20.py: aktual Tidak Mirip, prediksi Mirip
- mhs_05.py vs mhs_32.py: aktual Sangat Mirip, prediksi Mirip
- mhs_06.py vs mhs_09.py: aktual Tidak Mirip, prediksi Mirip
- mhs_06.py vs mhs_25.py: aktual Tidak Mirip, prediksi Mirip
- mhs_07.py vs mhs_17.py: aktual Tidak Mirip, prediksi Mirip
- mhs_07.py vs mhs_24.py: aktual Sangat Mirip, prediksi Mirip
- mhs_07.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_07.py vs mhs_34.py: aktual Tidak Mirip, prediksi Mirip
- mhs_08.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_08.py vs mhs_26.py: aktual Tidak Mirip, prediksi Mirip
- mhs_08.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_09.py vs mhs_10.py: aktual Tidak Mirip, prediksi Mirip
- mhs_09.py vs mhs_13.py: aktual Tidak Mirip, prediksi Mirip
- mhs_09.py vs mhs_16.py: aktual Tidak Mirip, prediksi Mirip
- mhs_09.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_09.py vs mhs_26.py: aktual Tidak Mirip, prediksi Mirip
- mhs_09.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_10.py vs mhs_16.py: aktual Tidak Mirip, prediksi Mirip
- mhs_10.py vs mhs_17.py: aktual Tidak Mirip, prediksi Mirip
- mhs_10.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_11.py vs mhs_15.py: aktual Sangat Mirip, prediksi Mirip
- mhs_11.py vs mhs_29.py: aktual Tidak Mirip, prediksi Mirip
- mhs_11.py vs mhs_34.py: aktual Tidak Mirip, prediksi Mirip
- mhs_12.py vs mhs_14.py: aktual Tidak Mirip, prediksi Mirip
- mhs_12.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_12.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_12.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_13.py vs mhs_14.py: aktual Tidak Mirip, prediksi Mirip
- mhs_14.py vs mhs_17.py: aktual Tidak Mirip, prediksi Mirip
- mhs_14.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_14.py vs mhs_20.py: aktual Tidak Mirip, prediksi Mirip
- mhs_14.py vs mhs_22.py: aktual Tidak Mirip, prediksi Mirip
- mhs_14.py vs mhs_27.py: aktual Tidak Mirip, prediksi Mirip
- mhs_15.py vs mhs_34.py: aktual Tidak Mirip, prediksi Mirip
- mhs_16.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_16.py vs mhs_26.py: aktual Tidak Mirip, prediksi Mirip
- mhs_16.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_17.py vs mhs_26.py: aktual Tidak Mirip, prediksi Mirip
- mhs_17.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_18.py vs mhs_19.py: aktual Tidak Mirip, prediksi Mirip
- mhs_18.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_18.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_19.py vs mhs_25.py: aktual Tidak Mirip, prediksi Mirip
- mhs_19.py vs mhs_34.py: aktual Mirip, prediksi Tidak Mirip
- mhs_19.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_20.py vs mhs_28.py: aktual Tidak Mirip, prediksi Mirip
- mhs_20.py vs mhs_34.py: aktual Tidak Mirip, prediksi Mirip
- mhs_21.py vs mhs_23.py: aktual Sangat Mirip, prediksi Mirip
- mhs_21.py vs mhs_27.py: aktual Tidak Mirip, prediksi Mirip
- mhs_22.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_22.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
- mhs_23.py vs mhs_27.py: aktual Tidak Mirip, prediksi Mirip
- mhs_24.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_24.py vs mhs_34.py: aktual Tidak Mirip, prediksi Mirip
- mhs_26.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_27.py vs mhs_30.py: aktual Tidak Mirip, prediksi Mirip
- mhs_28.py vs mhs_31.py: aktual Tidak Mirip, prediksi Mirip
- mhs_29.py vs mhs_34.py: aktual Tidak Mirip, prediksi Mirip
- mhs_33.py vs mhs_35.py: aktual Tidak Mirip, prediksi Mirip
