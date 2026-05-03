from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QLineEdit,
    QLabel, QMessageBox, QHeaderView, QComboBox, QFrame,
)
from PySide6.QtGui import QAction, QColor

from ui.film_dialog import FilmDialog


class MainWindow(QMainWindow):
    """Jendela utama: menampilkan daftar film dan aksi CRUD.
    File ini TIDAK boleh ada kode SQL langsung."""

    NAMA  = "Muhammad Rendi Maulana"
    NIM   = "F1D02310081"

    def __init__(self, db):
        super().__init__()
        self.db = db
        self._load_stylesheet()

        self.setWindowTitle("🎬 Movie Tracker")
        self.setGeometry(100, 80, 900, 620)

        self._build_ui()
        self._build_menu()
        self.load_data()

    # Stylesheet 
    def _load_stylesheet(self):
        try:
            with open("style.qss", "r") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print("Gagal load stylesheet:", e)

    # UI Build
    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(12)

        # Header
        header = QHBoxLayout()

        app_label = QLabel("🎬 Movie Tracker")
        app_label.setObjectName("appTitle")
        header.addWidget(app_label)

        header.addStretch()

        identity = QLabel(f"{self.NAMA}  |  NIM: {self.NIM}")
        identity.setObjectName("identityLabel")
        header.addWidget(identity)

        root.addLayout(header)

        # Garis pemisah
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setObjectName("separator")
        root.addWidget(sep)

        # Statistik
        stat_layout = QHBoxLayout()

        self.lbl_total = QLabel("Total: 0")
        self.lbl_total.setObjectName("statLabel")
        self.lbl_ditonton = QLabel("Ditonton: 0")
        self.lbl_ditonton.setObjectName("statLabelGreen")
        self.lbl_belum = QLabel("Belum: 0")
        self.lbl_belum.setObjectName("statLabelOrange")

        stat_layout.addWidget(self.lbl_total)
        stat_layout.addSpacing(20)
        stat_layout.addWidget(self.lbl_ditonton)
        stat_layout.addSpacing(20)
        stat_layout.addWidget(self.lbl_belum)
        stat_layout.addStretch()
        root.addLayout(stat_layout)

        # Toolbar
        toolbar = QHBoxLayout()
        toolbar.setSpacing(8)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍  Cari judul, genre, sutradara...")
        self.search_input.setObjectName("searchInput")
        self.search_input.textChanged.connect(self._cari)
        toolbar.addWidget(self.search_input, stretch=3)

        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["Semua Status", "Sudah Ditonton", "Belum Ditonton"])
        self.filter_combo.currentTextChanged.connect(self._filter_status)
        toolbar.addWidget(self.filter_combo, stretch=1)

        self.btn_tambah = QPushButton("➕  Tambah")
        self.btn_tambah.setObjectName("btnPrimary")
        self.btn_tambah.clicked.connect(self._tambah_film)
        toolbar.addWidget(self.btn_tambah)

        self.btn_edit = QPushButton("✏️  Edit")
        self.btn_edit.setObjectName("btnSecondary")
        self.btn_edit.clicked.connect(self._edit_film)
        toolbar.addWidget(self.btn_edit)

        self.btn_toggle = QPushButton("✅  Ubah Status")
        self.btn_toggle.setObjectName("btnToggle")
        self.btn_toggle.clicked.connect(self._toggle_status)
        toolbar.addWidget(self.btn_toggle)

        self.btn_hapus = QPushButton("🗑️  Hapus")
        self.btn_hapus.setObjectName("btnDanger")
        self.btn_hapus.clicked.connect(self._hapus_film)
        toolbar.addWidget(self.btn_hapus)

        root.addLayout(toolbar)

        # Tabel
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels(
            ["ID", "Judul", "Sutradara", "Genre", "Tahun", "Rating", "Status", "Catatan"]
        )
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(6, QHeaderView.Stretch)
        header.setSectionResizeMode(7, QHeaderView.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.doubleClicked.connect(self._edit_film)
        root.addWidget(self.table)

        # Status Bar
        self.statusBar().showMessage(
            f"Nama: {self.NAMA}  |  NIM: {self.NIM}  |  Siap digunakan"
        )

    # Menu Bar
    def _build_menu(self):
        mb = self.menuBar()

        # File
        menu_file = mb.addMenu("File")
        act_keluar = QAction("Keluar", self)
        act_keluar.triggered.connect(self.close)
        menu_file.addAction(act_keluar)

        # Data
        menu_data = mb.addMenu("Data")
        act_hapus_semua = QAction("Hapus Semua Film", self)
        act_hapus_semua.triggered.connect(self._hapus_semua)
        menu_data.addAction(act_hapus_semua)

        # Bantuan
        menu_bantuan = mb.addMenu("Bantuan")
        act_tentang = QAction("Tentang Aplikasi", self)
        act_tentang.triggered.connect(self._show_tentang)
        menu_bantuan.addAction(act_tentang)

    # Data Operations
    def load_data(self):
        data = self.db.ambil_semua()
        self._tampilkan(data)
        self._update_stat()

    def _tampilkan(self, rows):
        self.table.setRowCount(0)
        for r in rows:
            idx = self.table.rowCount()
            self.table.insertRow(idx)

            self.table.setItem(idx, 0, QTableWidgetItem(str(r['id'])))
            self.table.setItem(idx, 1, QTableWidgetItem(r['judul']))
            self.table.setItem(idx, 2, QTableWidgetItem(r['sutradara']))
            self.table.setItem(idx, 3, QTableWidgetItem(r['genre']))
            self.table.setItem(idx, 4, QTableWidgetItem(str(r['tahun'])))
            self.table.setItem(idx, 5, QTableWidgetItem(f"{r['rating']:.1f} ⭐"))
            self.table.setItem(idx, 6, QTableWidgetItem(r['status']))
            self.table.setItem(idx, 7, QTableWidgetItem(r['catatan'] or ""))

            # Warna baris
            color = QColor("#d4edda") if r['status'] == 'Sudah Ditonton' else QColor("#fff3cd")
            for col in range(self.table.columnCount()):
                item = self.table.item(idx, col)
                if item:
                    item.setBackground(color)

    def _update_stat(self):
        total    = self.db.hitung_total()
        ditonton = self.db.hitung_sudah_ditonton()
        belum    = total - ditonton
        self.lbl_total.setText(f"Total: {total} film")
        self.lbl_ditonton.setText(f"✅ Ditonton: {ditonton}")
        self.lbl_belum.setText(f"🕐 Belum: {belum}")
        self.statusBar().showMessage(
            f"Nama: {self.NAMA}  |  NIM: {self.NIM}  |  Total: {total} film"
        )

    def _get_selected_id(self):
        row = self.table.currentRow()
        if row < 0:
            return None
        item = self.table.item(row, 0)
        return int(item.text()) if item else None

    def _get_selected_row_data(self):
        row = self.table.currentRow()
        if row < 0:
            return None
        return {
            'id'       : int(self.table.item(row, 0).text()),
            'judul'    : self.table.item(row, 1).text(),
            'sutradara': self.table.item(row, 2).text(),
            'genre'    : self.table.item(row, 3).text(),
            'tahun'    : int(self.table.item(row, 4).text()),
            'rating'   : float(self.table.item(row, 5).text().replace(' ⭐', '')),
            'status'   : self.table.item(row, 6).text(),
            'catatan'  : self.table.item(row, 7).text(),
        }

    # Slots
    def _tambah_film(self):
        dlg = FilmDialog(self)
        if dlg.exec() and dlg.result_data:
            d = dlg.result_data
            self.db.tambah(d['judul'], d['genre'], d['tahun'], d['rating'],
                           d['status'], d['sutradara'], d['catatan'])
            self.load_data()
            QMessageBox.information(self, "Sukses", f"Film '{d['judul']}' berhasil ditambahkan!")

    def _edit_film(self):
        data = self._get_selected_row_data()
        if not data:
            QMessageBox.warning(self, "Peringatan", "Pilih film terlebih dahulu!")
            return
        dlg = FilmDialog(self, film_data=data)
        if dlg.exec() and dlg.result_data:
            d = dlg.result_data
            self.db.update(data['id'], d['judul'], d['genre'], d['tahun'], d['rating'],
                           d['status'], d['sutradara'], d['catatan'])
            self.load_data()
            QMessageBox.information(self, "Sukses", f"Film '{d['judul']}' berhasil diperbarui!")

    def _toggle_status(self):
        data = self._get_selected_row_data()
        if not data:
            QMessageBox.warning(self, "Peringatan", "Pilih film terlebih dahulu!")
            return
        status_baru = ('Belum Ditonton' if data['status'] == 'Sudah Ditonton'
                       else 'Sudah Ditonton')
        self.db.toggle_status(data['id'], status_baru)
        self.load_data()

    def _hapus_film(self):
        id_ = self._get_selected_id()
        if not id_:
            QMessageBox.warning(self, "Peringatan", "Pilih film terlebih dahulu!")
            return
        judul = self.table.item(self.table.currentRow(), 1).text()
        reply = QMessageBox.question(
            self, "Konfirmasi Hapus",
            f"Yakin ingin menghapus film:\n\"{judul}\"?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.db.hapus(id_)
            self.load_data()

    def _hapus_semua(self):
        if self.db.hitung_total() == 0:
            QMessageBox.information(self, "Info", "Tidak ada data untuk dihapus.")
            return
        reply = QMessageBox.question(
            self, "Konfirmasi Hapus Semua",
            "Yakin ingin menghapus SEMUA data film?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.db.hapus_semua()
            self.load_data()
            QMessageBox.information(self, "Sukses", "Semua data film berhasil dihapus.")

    def _cari(self):
        keyword = self.search_input.text().strip()
        data = self.db.cari(keyword) if keyword else self.db.ambil_semua()
        self._tampilkan(data)

    def _filter_status(self, status_text):
        if status_text == "Semua Status":
            data = self.db.ambil_semua()
        else:
            data = self.db.filter_status(status_text)
        self._tampilkan(data)

    def _show_tentang(self):
        QMessageBox.information(
            self, "Tentang Aplikasi",
            "🎬  Movie Tracker\n\n"
            "Aplikasi desktop untuk mencatat dan melacak\n"
            "koleksi film yang sudah atau ingin ditonton.\n\n"
            f"Nama  : {self.NAMA}\n"
            f"NIM   : {self.NIM}\n"
        )