from database.connection import get_connection
from database.init_db import DETECTION_RESULTS_SQL, migrate_detection_results

from ml.labels import (
    NOT_SIMILAR,
    SIMILAR,
    VERY_SIMILAR,
)


class DetectionRepository:
    @staticmethod
    def _table_exists(connection, table):
        row = connection.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?", (table,)
        ).fetchone()
        return row is not None

    # Jumlah source code yang dikumpulkan untuk satu tugas
    def count_submissions(self, assignment_id):
        connection = get_connection()
        try:
            if not self._table_exists(connection, "submissions"):
                return 0
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM submissions " "WHERE assignment_id = ?",
                (assignment_id,),
            ).fetchone()
        finally:
            connection.close()
        return row["total"]

    # Mengecek apakah tugas ini sudah pernah dideteksi
    def has_result(self, assignment_id):
        connection = get_connection()
        try:
            if not self._table_exists(connection, "detection_results"):
                return False
            row = connection.execute(
                "SELECT 1 FROM detection_results " "WHERE assignment_id = ? LIMIT 1",
                (assignment_id,),
            ).fetchone()
        finally:
            connection.close()
        return row is not None

    def ensure_table(self, connection):
        connection.execute(DETECTION_RESULTS_SQL)
        migrate_detection_results(connection)

    # Menyimpan hasil deteksi; hasil lama tugas ini dihapus terlebih dulu
    def save_results(self, assignment_id, results):
        rows = []
        for result in results:
            # (id kiriman A, id kiriman B, nilai kemiripan, kategori, cosine, catatan rentang)
            submission_a, submission_b, score, svm_label, cosine, note = result
            # Id kiriman diurutkan agar setiap pasangan hanya tersimpan satu kali
            first, second = sorted((submission_a, submission_b))
            rows.append((assignment_id, first, second, score, cosine, svm_label, note))
        connection = get_connection()
        try:
            self.ensure_table(connection)
            connection.execute(
                "DELETE FROM detection_results WHERE assignment_id = ?",
                (assignment_id,),
            )
            connection.executemany(
                """
                INSERT INTO detection_results
                    (assignment_id, submission_a_id, submission_b_id,
                     similarity_score, cosine_similarity, svm_label, decision_note)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                rows,
            )
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def delete_results(self, assignment_id):
        connection = get_connection()
        try:
            self.ensure_table(connection)
            connection.execute(
                "DELETE FROM detection_results WHERE assignment_id = ?",
                (assignment_id,),
            )
            connection.commit()
        finally:
            connection.close()

    # Mengambil hasil deteksi beserta data kedua mahasiswa; bisa difilter per kategori
    def find_results(self, assignment_id, labels=None):
        query = """
            SELECT
                detection_results.id,
                detection_results.assignment_id,
                detection_results.similarity_score,
                detection_results.cosine_similarity,
                detection_results.svm_label,
                detection_results.decision_note,
                detection_results.detected_at,
                submissions.id AS submission_a_id,
                student_a.nim AS nim_a,
                student_a.name AS name_a,
                submissions.file_name AS file_a,
                submissions.file_path AS path_a,
                submission_b.id AS submission_b_id,
                student_b.nim AS nim_b,
                student_b.name AS name_b,
                submission_b.file_name AS file_b,
                submission_b.file_path AS path_b
            FROM detection_results
            INNER JOIN submissions
                ON submissions.id = detection_results.submission_a_id
            INNER JOIN students AS student_a
                ON student_a.id = submissions.student_id
            INNER JOIN submissions AS submission_b
                ON submission_b.id = detection_results.submission_b_id
            INNER JOIN students AS student_b
                ON student_b.id = submission_b.student_id
            WHERE detection_results.assignment_id = ?
        """
        params = [assignment_id]
        if labels:
            marks = ", ".join("?" for _ in labels)
            query += f" AND detection_results.svm_label IN ({marks})"
            params.extend(labels)
        query += (
            " ORDER BY detection_results.similarity_score DESC"
        )
        connection = get_connection()
        try:
            self.ensure_table(connection)
            connection.commit()
            rows = connection.execute(query, params).fetchall()
        finally:
            connection.close()
        return rows

    # Hanya pasangan mirip dan sangat mirip, untuk tabel di halaman hasil
    def find_main_results(self, assignment_id):
        return self.find_results(assignment_id, labels=(VERY_SIMILAR, SIMILAR))

    # Jumlah pasangan per kategori untuk kartu ringkasan
    def count_by_label(self, assignment_id):
        counts = {NOT_SIMILAR: 0, SIMILAR: 0, VERY_SIMILAR: 0}
        connection = get_connection()
        try:
            self.ensure_table(connection)
            connection.commit()
            rows = connection.execute(
                "SELECT svm_label, COUNT(*) AS total FROM detection_results "
                "WHERE assignment_id = ? GROUP BY svm_label",
                (assignment_id,),
            ).fetchall()
        finally:
            connection.close()
        for row in rows:
            counts[row["svm_label"]] = row["total"]
        return counts

    # Jumlah seluruh pasangan hasil deteksi
    def count_results(self, assignment_id):
        connection = get_connection()
        try:
            self.ensure_table(connection)
            connection.commit()
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM detection_results "
                "WHERE assignment_id = ?",
                (assignment_id,),
            ).fetchone()
        finally:
            connection.close()
        return row["total"]
