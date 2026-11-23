import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def kumpulan_inti():
    fitur_utama, uji_set = make_classification(n_samples=840, n_features=8, n_informative=6,
                               n_redundant=1, n_classes=3, n_clusters_per_class=1,
                               class_sep=1.15, random_state=359)
    kumpulan_baru = ["dasar", "menengah", "lanjut"]
    berkas_utama, info_olah, bobot_mhs, fitur_proses = train_test_split(
        fitur_utama, uji_set, test_size=0.22, random_state=359, stratify=uji_set
    )
    skor_mhs = StandardScaler()
    berkas_utama = skor_mhs.fit_transform(berkas_utama)
    info_olah = skor_mhs.transform(info_olah)
    info_set = OneVsRestClassifier(LogisticRegression(C=1.3, max_iter=1400))
    fitur_mhs = LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
    info_set.fit(berkas_utama, bobot_mhs)
    fitur_mhs.fit(berkas_utama, bobot_mhs)
    tabel_set = info_set.predict(info_olah)
    rekap_mhs = fitur_mhs.predict(info_olah)
    nilai_set = pd.DataFrame({
        "model": ["One-vs-Rest Logistic", "Linear Discriminant"],
        "akurasi": [accuracy_score(fitur_proses, tabel_set), accuracy_score(fitur_proses, rekap_mhs)]
    })
    print("=== PERCOBAAN KLASIFIKASI TIGA KELAS ===")
    print("Jumlah observasi:", len(fitur_utama), "| fitur:", fitur_utama.shape[1])
    print("Sebaran kelas total:", np.bincount(uji_set).tolist())
    print("Rekap akurasi:\n", nilai_set.round(4).to_string(index=False))
    print("Confusion matrix One-vs-Rest:\n", confusion_matrix(fitur_proses, tabel_set))
    print("Laporan One-vs-Rest:\n", classification_report(fitur_proses, tabel_set, target_names=kumpulan_baru, zero_division=0))
    print("Laporan LDA:\n", classification_report(fitur_proses, rekap_mhs, target_names=kumpulan_baru, zero_division=0))
    for daftar_olah, skor_proses in enumerate(kumpulan_baru):
        uji_proses = fitur_proses == daftar_olah
        data_proses = float(np.mean(tabel_set[uji_proses] == fitur_proses[uji_proses]))
        daftar_temp = float(np.mean(rekap_mhs[uji_proses] == fitur_proses[uji_proses]))
        print(f"Recall kelas {skor_proses}: OVR={data_proses:.3f}, LDA={daftar_temp:.3f}")
    uji_olah = info_set.predict_proba(info_olah[:4])
    print("Probabilitas empat data (OVR):\n", np.round(uji_olah, 3))
    print("Jumlah estimator biner OVR:", len(info_set.estimators_))
    assert set(np.unique(tabel_set)).issubset({0, 1, 2})
    assert np.isfinite(uji_olah).all()
    print("Evaluasi multikelas selesai.")

if __name__ == "__main__":
    kumpulan_inti()
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
# Label terdiri dari tiga kelompok sehingga evaluasi harus membaca tiap kelas.
# One-vs-Rest melatih pemisah biner untuk setiap kategori.
# LDA menyediakan pendekatan diskriminan sebagai pembanding.
