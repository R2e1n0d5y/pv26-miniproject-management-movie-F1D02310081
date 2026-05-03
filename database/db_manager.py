import sqlite3

class DatabaseManager:
    """Mengelola semua operasi database (SQL).
    File ini TIDAK boleh import PySide6."""

    def __init__(self, db_name='movie.db'):
        self.db_name = db_name
        self.create_table()

    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn

    def create_table(self):
        with self.get_connection() as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS film (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    judul       TEXT    NOT NULL,
                    genre       TEXT    NOT NULL,
                    tahun       INTEGER NOT NULL,
                    rating      REAL    NOT NULL,
                    status      TEXT    NOT NULL CHECK(status IN ('Sudah Ditonton', 'Belum Ditonton')),
                    sutradara   TEXT    NOT NULL,
                    catatan     TEXT
                )
            ''')

    # CREATE
    def tambah(self, judul, genre, tahun, rating, status, sutradara, catatan):
        with self.get_connection() as conn:
            conn.execute(
                '''INSERT INTO film (judul, genre, tahun, rating, status, sutradara, catatan)
                   VALUES (?, ?, ?, ?, ?, ?, ?)''',
                (judul, genre, tahun, rating, status, sutradara, catatan)
            )

    # READ
    def ambil_semua(self):
        with self.get_connection() as conn:
            return conn.execute(
                'SELECT * FROM film ORDER BY id'
            ).fetchall()

    def cari(self, keyword):
        with self.get_connection() as conn:
            like = f'%{keyword}%'
            return conn.execute(
                '''SELECT * FROM film
                   WHERE judul LIKE ? OR genre LIKE ? OR sutradara LIKE ?
                   ORDER BY judul''',
                (like, like, like)
            ).fetchall()

    def filter_status(self, status):
        with self.get_connection() as conn:
            return conn.execute(
                'SELECT * FROM film WHERE status = ? ORDER BY judul',
                (status,)
            ).fetchall()

    # UPDATE
    def update(self, id, judul, genre, tahun, rating, status, sutradara, catatan):
        with self.get_connection() as conn:
            conn.execute(
                '''UPDATE film
                   SET judul=?, genre=?, tahun=?, rating=?, status=?, sutradara=?, catatan=?
                   WHERE id=?''',
                (judul, genre, tahun, rating, status, sutradara, catatan, id)
            )

    def toggle_status(self, id, status_baru):
        with self.get_connection() as conn:
            conn.execute(
                'UPDATE film SET status=? WHERE id=?',
                (status_baru, id)
            )

    # DELETE
    def hapus(self, id):
        with self.get_connection() as conn:
            conn.execute('DELETE FROM film WHERE id=?', (id,))

    def hapus_semua(self):
        with self.get_connection() as conn:
            conn.execute('DELETE FROM film')

    # STATS
    def hitung_total(self):
        with self.get_connection() as conn:
            return conn.execute('SELECT COUNT(*) FROM film').fetchone()[0]

    def hitung_sudah_ditonton(self):
        with self.get_connection() as conn:
            return conn.execute(
                "SELECT COUNT(*) FROM film WHERE status='Sudah Ditonton'"
            ).fetchone()[0]