from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox,
    QTextEdit, QPushButton, QLabel, QMessageBox, QFrame
)
from PySide6.QtCore import Qt

from logic.validator import Validator


class FilmDialog(QDialog):
    """Dialog terpisah untuk tambah / edit data film.
    File ini TIDAK boleh ada kode SQL langsung."""

    def __init__(self, parent=None, film_data=None):
        super().__init__(parent)
        self.film_data = film_data 
        self.result_data = None

        judul_window = "Edit Film" if film_data else "Tambah Film Baru"
        self.setWindowTitle(judul_window)
        self.setMinimumWidth(480)
        self.setModal(True)

        self._build_ui()
        if film_data:
            self._isi_data(film_data)

    # UI
    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setSpacing(16)
        root.setContentsMargins(24, 24, 24, 24)

        # Header
        header_label = QLabel("🎬 " + ("Edit Film" if self.film_data else "Tambah Film Baru"))
        header_label.setObjectName("dialogHeader")
        root.addWidget(header_label)

        # Garis pemisah
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setObjectName("separator")
        root.addWidget(line)

        # Form
        form = QFormLayout()
        form.setSpacing(10)
        form.setLabelAlignment(Qt.AlignRight)

        # Judul
        self.judul_input = QLineEdit()
        self.judul_input.setPlaceholderText("Contoh: Interstellar")
        form.addRow("Judul Film *:", self.judul_input)

        # Sutradara
        self.sutradara_input = QLineEdit()
        self.sutradara_input.setPlaceholderText("Contoh: Christopher Nolan")
        form.addRow("Sutradara *:", self.sutradara_input)

        # Genre
        self.genre_input = QComboBox()
        self.genre_input.addItems(Validator.GENRE_VALID)
        form.addRow("Genre *:", self.genre_input)

        # Tahun
        self.tahun_input = QSpinBox()
        self.tahun_input.setRange(1888, 2100)
        self.tahun_input.setValue(2024)
        form.addRow("Tahun Rilis *:", self.tahun_input)

        # Rating
        self.rating_input = QDoubleSpinBox()
        self.rating_input.setRange(0.0, 10.0)
        self.rating_input.setSingleStep(0.1)
        self.rating_input.setDecimals(1)
        self.rating_input.setValue(7.0)
        self.rating_input.setSuffix(" / 10")
        form.addRow("Rating *:", self.rating_input)

        # Status
        self.status_input = QComboBox()
        self.status_input.addItems(Validator.STATUS_VALID)
        form.addRow("Status *:", self.status_input)

        # Catatan
        self.catatan_input = QTextEdit()
        self.catatan_input.setPlaceholderText("Catatan pribadi tentang film ini... (opsional)")
        self.catatan_input.setMaximumHeight(90)
        form.addRow("Catatan:", self.catatan_input)

        root.addLayout(form)

        # Tombol
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)

        self.btn_simpan = QPushButton("💾  Simpan")
        self.btn_simpan.setObjectName("btnPrimary")
        self.btn_simpan.clicked.connect(self._simpan)

        self.btn_batal = QPushButton("✖  Batal")
        self.btn_batal.setObjectName("btnSecondary")
        self.btn_batal.clicked.connect(self.reject)

        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_batal)
        btn_layout.addWidget(self.btn_simpan)
        root.addLayout(btn_layout)

    # Bantu
    def _isi_data(self, data):
        """Isi form dengan data film yang dipilih (mode edit)."""
        self.judul_input.setText(data['judul'])
        self.sutradara_input.setText(data['sutradara'])
        idx_genre = self.genre_input.findText(data['genre'])
        if idx_genre >= 0:
            self.genre_input.setCurrentIndex(idx_genre)
        self.tahun_input.setValue(int(data['tahun']))
        self.rating_input.setValue(float(data['rating']))
        idx_status = self.status_input.findText(data['status'])
        if idx_status >= 0:
            self.status_input.setCurrentIndex(idx_status)
        self.catatan_input.setPlainText(data['catatan'] or "")

    def _simpan(self):
        judul     = self.judul_input.text().strip()
        genre     = self.genre_input.currentText()
        tahun     = self.tahun_input.value()
        rating    = self.rating_input.value()
        status    = self.status_input.currentText()
        sutradara = self.sutradara_input.text().strip()
        catatan   = self.catatan_input.toPlainText().strip()

        valid, errors = Validator.validasi_semua(judul, genre, tahun, rating, status, sutradara)
        if not valid:
            QMessageBox.warning(self, "Validasi Gagal", "• " + "\n• ".join(errors))
            return

        self.result_data = {
            'judul': judul,
            'genre': genre,
            'tahun': tahun,
            'rating': rating,
            'status': status,
            'sutradara': sutradara,
            'catatan': catatan,
        }
        self.accept()