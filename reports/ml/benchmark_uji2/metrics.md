# Benchmark uji2

10 file, 45 pasangan (42 pasangan tanpa label dianggap Tidak Mirip).

| Metode | Akurasi | F1 macro (kelas yang ada) | F1 macro (3 kelas) |
|---|---|---|---|
| CodeBERT + SVM | 1.0000 | 1.0000 | 1.0000 |

Confusion matrix CodeBERT + SVM (baris aktual, kolom prediksi: Tidak Mirip, Mirip, Sangat Mirip):

```
[42, 0, 0]
[0, 2, 0]
[0, 0, 1]
```

Semua pasangan diprediksi benar.
