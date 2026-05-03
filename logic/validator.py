class Validator:
    """Validasi input data film.
    File ini TIDAK boleh import PySide6 atau sqlite3."""

    GENRE_VALID = ['Action', 'Comedy', 'Drama', 'Horror', 'Romance',
                   'Sci-Fi', 'Thriller', 'Animation', 'Documentary', 'Fantasy']
    STATUS_VALID = ['Sudah Ditonton', 'Belum Ditonton']

    @staticmethod
    def validasi_judul(judul):
        if not judul or not judul.strip():
            return False, "Judul tidak boleh kosong."
        if len(judul.strip()) < 1:
            return False, "Judul terlalu pendek."
        return True, ""

    @staticmethod
    def validasi_genre(genre):
        if not genre or not genre.strip():
            return False, "Genre tidak boleh kosong."
        if genre not in Validator.GENRE_VALID:
            return False, f"Genre harus salah satu dari: {', '.join(Validator.GENRE_VALID)}."
        return True, ""

    @staticmethod
    def validasi_tahun(tahun):
        if tahun is None:
            return False, "Tahun tidak boleh kosong."
        if not isinstance(tahun, int):
            return False, "Tahun harus berupa angka."
        if tahun < 1888 or tahun > 2100:
            return False, "Tahun tidak valid (1888–2100)."
        return True, ""

    @staticmethod
    def validasi_rating(rating):
        if rating is None:
            return False, "Rating tidak boleh kosong."
        try:
            r = float(rating)
        except (TypeError, ValueError):
            return False, "Rating harus berupa angka."
        if r < 0.0 or r > 10.0:
            return False, "Rating harus antara 0.0 dan 10.0."
        return True, ""

    @staticmethod
    def validasi_status(status):
        if not status:
            return False, "Status tidak boleh kosong."
        if status not in Validator.STATUS_VALID:
            return False, "Status harus 'Sudah Ditonton' atau 'Belum Ditonton'."
        return True, ""

    @staticmethod
    def validasi_sutradara(sutradara):
        if not sutradara or not sutradara.strip():
            return False, "Nama sutradara tidak boleh kosong."
        return True, ""

    @staticmethod
    def validasi_semua(judul, genre, tahun, rating, status, sutradara):
        errors = []

        ok, msg = Validator.validasi_judul(judul)
        if not ok:
            errors.append(msg)

        ok, msg = Validator.validasi_genre(genre)
        if not ok:
            errors.append(msg)

        ok, msg = Validator.validasi_tahun(tahun)
        if not ok:
            errors.append(msg)

        ok, msg = Validator.validasi_rating(rating)
        if not ok:
            errors.append(msg)

        ok, msg = Validator.validasi_status(status)
        if not ok:
            errors.append(msg)

        ok, msg = Validator.validasi_sutradara(sutradara)
        if not ok:
            errors.append(msg)

        return len(errors) == 0, errors