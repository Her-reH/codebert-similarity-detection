from database.connection import get_connection

# Tabel pengumpulan tugas: satu mahasiswa hanya punya satu kiriman per tugas
SUBMISSIONS_SQL = """
    CREATE TABLE IF NOT EXISTS submissions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        assignment_id INTEGER NOT NULL,
        student_id INTEGER NOT NULL,
        file_name TEXT NOT NULL,
        file_path TEXT NOT NULL,
        submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        UNIQUE (assignment_id, student_id),
        FOREIGN KEY (assignment_id) REFERENCES assignments(id) ON DELETE CASCADE,
        FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
    )
"""

# Tabel hasil deteksi: satu baris untuk setiap pasangan source code dalam satu tugas
DETECTION_RESULTS_SQL = """
    CREATE TABLE IF NOT EXISTS detection_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        assignment_id INTEGER NOT NULL,
        submission_a_id INTEGER NOT NULL,
        submission_b_id INTEGER NOT NULL,
        similarity_score REAL NOT NULL
            CHECK (similarity_score >= 0 AND similarity_score <= 100),
        cosine_similarity REAL,
        svm_label INTEGER NOT NULL CHECK (svm_label IN (0, 1, 2)),
        decision_note TEXT,
        detected_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        CHECK (submission_a_id < submission_b_id),
        UNIQUE (assignment_id, submission_a_id, submission_b_id),
        FOREIGN KEY (assignment_id) REFERENCES assignments(id) ON DELETE CASCADE,
        FOREIGN KEY (submission_a_id) REFERENCES submissions(id) ON DELETE CASCADE,
        FOREIGN KEY (submission_b_id) REFERENCES submissions(id) ON DELETE CASCADE
    )
"""


# Menyesuaikan struktur tabel hasil deteksi versi lama tanpa menghapus datanya
def migrate_detection_results(connection):
    columns = {
        row[1] for row in connection.execute("PRAGMA table_info(detection_results)")
    }

    if not columns:
        return

    for name, kind in (("cosine_similarity", "REAL"), ("decision_note", "TEXT")):
        if name not in columns:
            connection.execute(f"ALTER TABLE detection_results ADD COLUMN {name} {kind}")

    for name in ("svm_probability", "raw_svm_label"):
        if name in columns:
            connection.execute(f"ALTER TABLE detection_results DROP COLUMN {name}")


# Template tabel mata kuliah; nama tabel diisi lewat format agar bisa dipakai saat migrasi
COURSES_SQL = """
    CREATE TABLE IF NOT EXISTS {table} (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        campus_id INTEGER NOT NULL,
        name TEXT NOT NULL COLLATE NOCASE,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        UNIQUE (campus_id, name),
        FOREIGN KEY (campus_id) REFERENCES campuses(id)
    )
"""

# Satu mata kuliah dapat diampu oleh lebih dari satu dosen, dan satu dosen dapat
# mengampu lebih dari satu mata kuliah (relasi banyak-ke-banyak).
COURSE_LECTURERS_SQL = """
    CREATE TABLE IF NOT EXISTS course_lecturers (
        course_id INTEGER NOT NULL,
        lecturer_id INTEGER NOT NULL,
        PRIMARY KEY (course_id, lecturer_id),
        FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
        FOREIGN KEY (lecturer_id) REFERENCES lecturers(id) ON DELETE CASCADE
    )
"""


def migrate_course_lecturers(connection):
    # Pindahkan kolom courses.lecturer_id lama ke tabel course_lecturers tanpa menghapus data.
    connection.execute(COURSE_LECTURERS_SQL)
    columns = {row[1] for row in connection.execute("PRAGMA table_info(courses)")}

    if "lecturer_id" not in columns:
        return

    connection.execute(
        "INSERT OR IGNORE INTO course_lecturers (course_id, lecturer_id) "
        "SELECT id, lecturer_id FROM courses"
    )
    connection.commit()

    # Kolom lecturer_id dibuang dengan membangun ulang tabel courses.
    connection.execute("PRAGMA foreign_keys = OFF")
    try:
        connection.execute(COURSES_SQL.format(table="courses_baru"))
        connection.execute(
            "INSERT INTO courses_baru (id, campus_id, name, created_at, updated_at) "
            "SELECT id, campus_id, name, created_at, updated_at FROM courses"
        )
        connection.execute("DROP TABLE courses")
        connection.execute("ALTER TABLE courses_baru RENAME TO courses")
        connection.commit()
    finally:
        connection.execute("PRAGMA foreign_keys = ON")


# Token link pemulihan password; yang disimpan hanya hash token, bukan token aslinya
PASSWORD_RESET_TOKENS_SQL = """
    CREATE TABLE IF NOT EXISTS password_reset_tokens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        token_hash TEXT NOT NULL UNIQUE,
        expires_at TEXT NOT NULL,
        used_at TEXT,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )
"""


# Menghapus tabel token versi lama (yang masih memakai kolom salt)
def migrate_password_reset_tokens(connection):
    columns = [
        row[1] for row in connection.execute("PRAGMA table_info(password_reset_tokens)")
    ]

    if "salt" in columns:
        connection.execute("DROP TABLE password_reset_tokens")


def create_tables():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS campuses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login_id TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK (role IN ('student', 'lecturer', 'admin')),
            campus_id INTEGER NOT NULL,
            account_status TEXT NOT NULL DEFAULT 'aktif'
                CHECK (account_status IN ('aktif', 'nonaktif')),
            failed_login_attempts INTEGER NOT NULL DEFAULT 0,
            blocked_until TEXT,
            is_first_login INTEGER NOT NULL DEFAULT 1,
            recovery_email TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campus_id) REFERENCES campuses(id)
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            nim INTEGER NOT NULL UNIQUE,
            name TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS lecturers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            nid INTEGER NOT NULL UNIQUE,
            name TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            nia INTEGER NOT NULL UNIQUE,
            name TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    connection.execute(COURSES_SQL.format(table="courses"))
    migrate_course_lecturers(connection)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            title TEXT NOT NULL COLLATE NOCASE,
            description TEXT NOT NULL,
            deadline TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            UNIQUE (course_id, title),
            FOREIGN KEY (course_id) REFERENCES courses(id)
        )
    """)

    migrate_password_reset_tokens(connection)

    connection.execute(PASSWORD_RESET_TOKENS_SQL)

    connection.execute(SUBMISSIONS_SQL)
    connection.execute(DETECTION_RESULTS_SQL)
    migrate_detection_results(connection)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_tables()
    print("Database berhasil dibuat.")
