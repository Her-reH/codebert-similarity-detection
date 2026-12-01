from database.connection import get_connection
from services.password_service import PasswordService

# Data contoh (dummy) untuk mengisi database awal
CAMPUSES = ["Ancol", "Serpong"]


ADMINS = [
    ("11110001", "Admin Ancol 1", "admin.ancol1@example.com", "Ancol"),
    ("11110002", "Admin Ancol 2", "admin.ancol2@example.com", "Ancol"),
    ("11110003", "Admin Serpong 1", "admin.serpong1@example.com", "Serpong"),
    ("11110004", "Admin Serpong 2", "admin.serpong2@example.com", "Serpong"),
]


LECTURERS = [
    ("22220001", "Dosen Ancol 1", "dosen.ancol1@example.com", "Ancol"),
    ("22220002", "Dosen Ancol 2", "dosen.ancol2@example.com", "Ancol"),
    ("22220003", "Dosen Ancol 3", "dosen.ancol3@example.com", "Ancol"),
    ("22220004", "Dosen Ancol 4", "dosen.ancol4@example.com", "Ancol"),
    ("22220005", "Dosen Ancol 5", "dosen.ancol5@example.com", "Ancol"),
    ("22220006", "Dosen Serpong 1", "dosen.serpong1@example.com", "Serpong"),
    ("22220007", "Dosen Serpong 2", "dosen.serpong2@example.com", "Serpong"),
    ("22220008", "Dosen Serpong 3", "dosen.serpong3@example.com", "Serpong"),
    ("22220009", "Dosen Serpong 4", "dosen.serpong4@example.com", "Serpong"),
    ("22220010", "Dosen Serpong 5", "dosen.serpong5@example.com", "Serpong"),
]


STUDENTS = [
    ("33330001", "Mahasiswa Ancol 1", "mahasiswa.ancol1@example.com", "Ancol"),
    ("33330002", "Mahasiswa Ancol 2", "mahasiswa.ancol2@example.com", "Ancol"),
    ("33330003", "Mahasiswa Ancol 3", "mahasiswa.ancol3@example.com", "Ancol"),
    ("33330004", "Mahasiswa Ancol 4", "mahasiswa.ancol4@example.com", "Ancol"),
    ("33330005", "Mahasiswa Ancol 5", "mahasiswa.ancol5@example.com", "Ancol"),
    ("33330006", "Mahasiswa Ancol 6", "mahasiswa.ancol6@example.com", "Ancol"),
    ("33330007", "Mahasiswa Ancol 7", "mahasiswa.ancol7@example.com", "Ancol"),
    ("33330008", "Mahasiswa Ancol 8", "mahasiswa.ancol8@example.com", "Ancol"),
    ("33330009", "Mahasiswa Ancol 9", "mahasiswa.ancol9@example.com", "Ancol"),
    ("33330010", "Mahasiswa Ancol 10", "mahasiswa.ancol10@example.com", "Ancol"),
    ("33330011", "Mahasiswa Serpong 1", "mahasiswa.serpong1@example.com", "Serpong"),
    ("33330012", "Mahasiswa Serpong 2", "mahasiswa.serpong2@example.com", "Serpong"),
    ("33330013", "Mahasiswa Serpong 3", "mahasiswa.serpong3@example.com", "Serpong"),
    ("33330014", "Mahasiswa Serpong 4", "mahasiswa.serpong4@example.com", "Serpong"),
    ("33330015", "Mahasiswa Serpong 5", "mahasiswa.serpong5@example.com", "Serpong"),
    ("33330016", "Mahasiswa Serpong 6", "mahasiswa.serpong6@example.com", "Serpong"),
    ("33330017", "Mahasiswa Serpong 7", "mahasiswa.serpong7@example.com", "Serpong"),
    ("33330018", "Mahasiswa Serpong 8", "mahasiswa.serpong8@example.com", "Serpong"),
    ("33330019", "Mahasiswa Serpong 9", "mahasiswa.serpong9@example.com", "Serpong"),
    ("33330020", "Mahasiswa Serpong 10", "mahasiswa.serpong10@example.com", "Serpong"),
]


# (nama mata kuliah, daftar NID dosen pengampu, kampus).
# Satu mata kuliah dapat diampu lebih dari satu dosen.
COURSES = [
    ("Machine Learning", ["22220001", "22220005"], "Ancol"),
    ("Pengolahan Citra Digital", ["22220002"], "Ancol"),
    ("Computer Vision", ["22220003"], "Ancol"),
    ("Blockchain Algorithm", ["22220004"], "Ancol"),
    ("Machine Learning", ["22220006"], "Serpong"),
    ("Pengolahan Citra Digital", ["22220007"], "Serpong"),
]


# Menambahkan kampus bila belum ada lalu mengambil id-nya
def get_campus_ids(connection):
    campus_ids = {}

    for campus_name in CAMPUSES:
        connection.execute(
            """
            INSERT OR IGNORE INTO campuses (name)
            VALUES (?)
            """,
            (campus_name,),
        )

        campus = connection.execute(
            """
            SELECT id
            FROM campuses
            WHERE name = ?
            """,
            (campus_name,),
        ).fetchone()

        campus_ids[campus_name] = campus["id"]

    return campus_ids


def create_user(connection, password_hash, login_id, role, campus_id, recovery_email):
    connection.execute(
        """
        INSERT OR IGNORE INTO users (
            login_id,
            password_hash,
            role,
            campus_id,
            account_status,
            failed_login_attempts,
            blocked_until,
            is_first_login,
            recovery_email
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (login_id, password_hash, role, campus_id, "aktif", 0, None, 1, recovery_email),
    )

    return connection.execute(
        """
        SELECT id
        FROM users
        WHERE login_id = ?
        """,
        (login_id,),
    ).fetchone()["id"]


def create_admins(connection, campus_ids, password_hash):
    for nia, name, email, campus_name in ADMINS:
        user_id = create_user(
            connection, password_hash, nia, "admin", campus_ids[campus_name], email
        )

        connection.execute(
            """
            INSERT OR IGNORE INTO admins (
                user_id,
                nia,
                name
            )
            VALUES (?, ?, ?)
            """,
            (user_id, nia, name),
        )


def create_lecturers(connection, campus_ids, password_hash):
    for nid, name, email, campus_name in LECTURERS:
        user_id = create_user(
            connection, password_hash, nid, "lecturer", campus_ids[campus_name], email
        )

        connection.execute(
            """
            INSERT OR IGNORE INTO lecturers (
                user_id,
                nid,
                name
            )
            VALUES (?, ?, ?)
            """,
            (user_id, nid, name),
        )


def create_students(connection, campus_ids, password_hash):
    for nim, name, email, campus_name in STUDENTS:
        user_id = create_user(
            connection, password_hash, nim, "student", campus_ids[campus_name], email
        )

        connection.execute(
            """
            INSERT OR IGNORE INTO students (
                user_id,
                nim,
                name
            )
            VALUES (?, ?, ?)
            """,
            (user_id, nim, name),
        )


def create_courses(connection, campus_ids):
    for name, nids, campus_name in COURSES:
        connection.execute(
            """
            INSERT OR IGNORE INTO courses (
                campus_id,
                name
            )
            VALUES (?, ?)
            """,
            (campus_ids[campus_name], name),
        )
        course = connection.execute(
            """
            SELECT id
            FROM courses
            WHERE campus_id = ?
            AND name = ?
            """,
            (campus_ids[campus_name], name),
        ).fetchone()

        for nid in nids:
            lecturer = connection.execute(
                """
                SELECT id
                FROM lecturers
                WHERE nid = ?
                """,
                (nid,),
            ).fetchone()

            connection.execute(
                """
                INSERT OR IGNORE INTO course_lecturers (
                    course_id,
                    lecturer_id
                )
                VALUES (?, ?)
                """,
                (course["id"], lecturer["id"]),
            )


# Mengisi database dengan data contoh; password awal di-hash sebelum disimpan
def seed_database():
    connection = get_connection()
    password_service = PasswordService()

    campus_ids = get_campus_ids(connection)

    student_password = password_service.hash_password("Student123!")

    lecturer_password = password_service.hash_password("Lecturer123!")

    admin_password = password_service.hash_password("Admin123!")

    create_students(connection, campus_ids, student_password)

    create_lecturers(connection, campus_ids, lecturer_password)

    create_admins(connection, campus_ids, admin_password)

    create_courses(connection, campus_ids)

    connection.commit()
    connection.close()

    print("Dummy data berhasil dibuat.")
    print()
    print("Admin   : 4")
    print("Dosen   : 10")
    print("Mahasiswa: 20")
    print("Mata Kuliah: 6")
    print()
    print("Password Admin     : Admin123!")
    print("Password Dosen     : Lecturer123!")
    print("Password Mahasiswa : Student123!")


if __name__ == "__main__":
    seed_database()
