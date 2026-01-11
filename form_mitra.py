# form_mitra.py (versi manual tanpa .ui - lengkap CRUD Mitra)
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QTableWidget, QTableWidgetItem
)
from crud_perkantoran import CrudPerkantoran

class FormMitra(QDialog):
    def __init__(self, crud: CrudPerkantoran, parent=None):
        super().__init__(parent)
        self.crud = crud
        self.setWindowTitle("Data Mitra")
        self.resize(800, 500)

        # Layout utama
        layout = QVBoxLayout(self)

        # Form input
        form_layout = QFormLayout()
        self.lineNamaMitra = QLineEdit()
        self.lineAlamat = QLineEdit()
        self.lineKontak = QLineEdit()
        self.lineJenisKerjasama = QLineEdit()

        form_layout.addRow("Nama Mitra:", self.lineNamaMitra)
        form_layout.addRow("Alamat:", self.lineAlamat)
        form_layout.addRow("Kontak:", self.lineKontak)
        form_layout.addRow("Jenis Kerjasama:", self.lineJenisKerjasama)

        layout.addLayout(form_layout)

        # Tombol CRUD
        btn_layout = QHBoxLayout()
        self.btnTambah = QPushButton("Tambah")
        self.btnUbah = QPushButton("Ubah")
        self.btnHapus = QPushButton("Hapus")
        self.btnBersihkan = QPushButton("Bersihkan")
        btn_layout.addWidget(self.btnTambah)
        btn_layout.addWidget(self.btnUbah)
        btn_layout.addWidget(self.btnHapus)
        btn_layout.addWidget(self.btnBersihkan)
        layout.addLayout(btn_layout)

        # Tabel Mitra
        self.tableMitra = QTableWidget()
        self.tableMitra.setColumnCount(5)
        self.tableMitra.setHorizontalHeaderLabels([
            "ID", "Nama Mitra", "Alamat", "Kontak", "Jenis Kerjasama"
        ])
        layout.addWidget(self.tableMitra)

        # Event tombol
        self.btnTambah.clicked.connect(self.tambah_mitra)
        self.btnUbah.clicked.connect(self.ubah_mitra)
        self.btnHapus.clicked.connect(self.hapus_mitra)
        self.btnBersihkan.clicked.connect(self.bersihkan_form)
        self.tableMitra.clicked.connect(self.tampilkan_data_ke_form)

        # Load data awal
        self.muattabel()

    def muattabel(self):
        data = self.crud.ambil_semua_mitra()
        self.tableMitra.setRowCount(len(data))
        for row_idx, row in enumerate(data):
            self.tableMitra.setItem(row_idx, 0, QTableWidgetItem(str(row['id_mitra'])))
            self.tableMitra.setItem(row_idx, 1, QTableWidgetItem(row['nama_mitra']))
            self.tableMitra.setItem(row_idx, 2, QTableWidgetItem(row['alamat']))
            self.tableMitra.setItem(row_idx, 3, QTableWidgetItem(row['kontak']))
            self.tableMitra.setItem(row_idx, 4, QTableWidgetItem(row['jenis_kerjasama']))
        self.tableMitra.resizeColumnsToContents()

    def tambah_mitra(self):
        nama = self.lineNamaMitra.text().strip()
        alamat = self.lineAlamat.text().strip()
        kontak = self.lineKontak.text().strip()
        kerjasama = self.lineJenisKerjasama.text().strip()

        if not nama:
            QMessageBox.warning(self, "Peringatan", "Nama Mitra wajib diisi!")
            return

        self.crud.simpan_mitra(nama, alamat, kontak, kerjasama)
        QMessageBox.information(self, "Sukses", "Data mitra berhasil ditambahkan!")
        self.muattabel()
        self.bersihkan_form()

    def ubah_mitra(self):
        row = self.tableMitra.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        id_mitra = self.tableMitra.item(row, 0).text()
        nama = self.lineNamaMitra.text().strip()
        alamat = self.lineAlamat.text().strip()
        kontak = self.lineKontak.text().strip()
        kerjasama = self.lineJenisKerjasama.text().strip()

        if not nama:
            QMessageBox.warning(self, "Peringatan", "Nama Mitra wajib diisi!")
            return

        self.crud.ubah_mitra(id_mitra, nama, alamat, kontak, kerjasama)
        QMessageBox.information(self, "Sukses", "Data mitra berhasil diubah!")
        self.muattabel()
        self.bersihkan_form()

    def hapus_mitra(self):
        row = self.tableMitra.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih baris di tabel!")
            return

        id_mitra = self.tableMitra.item(row, 0).text()
        if QMessageBox.question(self, "Konfirmasi", f"Hapus mitra ID {id_mitra}?") == QMessageBox.Yes:
            self.crud.hapus_mitra(id_mitra)
            self.muattabel()
            self.bersihkan_form()

    def bersihkan_form(self):
        self.lineNamaMitra.clear()
        self.lineAlamat.clear()
        self.lineKontak.clear()
        self.lineJenisKerjasama.clear()

    def tampilkan_data_ke_form(self):
        row = self.tableMitra.currentRow()
        if row < 0:
            return
        self.lineNamaMitra.setText(self.tableMitra.item(row, 1).text())
        self.lineAlamat.setText(self.tableMitra.item(row, 2).text())
        self.lineKontak.setText(self.tableMitra.item(row, 3).text())
        self.lineJenisKerjasama.setText(self.tableMitra.item(row, 4).text())
