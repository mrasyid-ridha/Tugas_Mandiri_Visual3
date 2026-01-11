# form_jabatan.py (versi manual tanpa .ui - lengkap CRUD Jabatan)
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QTableWidget, QTableWidgetItem
)
from crud_perkantoran import CrudPerkantoran

class FormJabatan(QDialog):
    def __init__(self, crud: CrudPerkantoran, parent=None):
        super().__init__(parent)
        self.crud = crud
        self.setWindowTitle("Data Jabatan")
        self.resize(700, 500)

        # Layout utama
        layout = QVBoxLayout(self)

        # Form input jabatan
        form_layout = QFormLayout()
        self.lineKdJabatan = QLineEdit()
        self.lineNamaJabatan = QLineEdit()
        self.lineGajiPokok = QLineEdit()
        self.lineTunjangan = QLineEdit()
        self.linePotonganDefault = QLineEdit()

        form_layout.addRow("Kode Jabatan:", self.lineKdJabatan)
        form_layout.addRow("Nama Jabatan:", self.lineNamaJabatan)
        form_layout.addRow("Gaji Pokok:", self.lineGajiPokok)
        form_layout.addRow("Tunjangan:", self.lineTunjangan)
        form_layout.addRow("Potongan Default:", self.linePotonganDefault)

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

        # Tabel Jabatan
        self.tableJabatan = QTableWidget()
        self.tableJabatan.setColumnCount(5)
        self.tableJabatan.setHorizontalHeaderLabels([
            "Kode", "Nama Jabatan", "Gaji Pokok", "Tunjangan", "Potongan Default"
        ])
        layout.addWidget(self.tableJabatan)

        # Event tombol
        self.btnTambah.clicked.connect(self.tambah_jabatan)
        self.btnUbah.clicked.connect(self.ubah_jabatan)
        self.btnHapus.clicked.connect(self.hapus_jabatan)
        self.btnBersihkan.clicked.connect(self.bersihkan_form)
        self.tableJabatan.clicked.connect(self.tampilkan_data_ke_form)

        # Load data awal
        self.muattabel()

    def muattabel(self):
        data = self.crud.ambil_semua_jabatan()
        self.tableJabatan.setRowCount(len(data))
        for row_idx, row in enumerate(data):
            self.tableJabatan.setItem(row_idx, 0, QTableWidgetItem(row['kd_jabatan']))
            self.tableJabatan.setItem(row_idx, 1, QTableWidgetItem(row['nama_jabatan']))
            self.tableJabatan.setItem(row_idx, 2, QTableWidgetItem(str(row['gaji_pokok'])))
            self.tableJabatan.setItem(row_idx, 3, QTableWidgetItem(str(row['tunjangan'])))
            self.tableJabatan.setItem(row_idx, 4, QTableWidgetItem(str(row['potongan_default'])))
        self.tableJabatan.resizeColumnsToContents()

    def tambah_jabatan(self):
        kd = self.lineKdJabatan.text().strip()
        nama = self.lineNamaJabatan.text().strip()
        pokok = self.lineGajiPokok.text().strip()
        tunjangan = self.lineTunjangan.text().strip()
        potongan = self.linePotonganDefault.text().strip()

        if not all([kd, nama]):
            QMessageBox.warning(self, "Peringatan", "Kode dan Nama Jabatan wajib diisi!")
            return

        try:
            pokok = int(pokok) if pokok else 0
            tunjangan = int(tunjangan) if tunjangan else 0
            potongan = int(potongan) if potongan else 0
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Gaji, tunjangan, potongan harus angka!")
            return

        self.crud.simpan_jabatan(kd, nama, pokok, tunjangan, potongan)
        QMessageBox.information(self, "Sukses", "Jabatan berhasil ditambahkan!")
        self.muattabel()
        self.bersihkan_form()

    def ubah_jabatan(self):
        kd = self.lineKdJabatan.text().strip()
        if not kd:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel terlebih dahulu!")
            return

        nama = self.lineNamaJabatan.text().strip()
        pokok = self.lineGajiPokok.text().strip()
        tunjangan = self.lineTunjangan.text().strip()
        potongan = self.linePotonganDefault.text().strip()

        try:
            pokok = int(pokok) if pokok else 0
            tunjangan = int(tunjangan) if tunjangan else 0
            potongan = int(potongan) if potongan else 0
        except ValueError:
            QMessageBox.warning(self, "Peringatan", "Gaji, tunjangan, potongan harus angka!")
            return

        self.crud.ubah_jabatan(kd, nama, pokok, tunjangan, potongan)
        QMessageBox.information(self, "Sukses", "Jabatan berhasil diubah!")
        self.muattabel()
        self.bersihkan_form()

    def hapus_jabatan(self):
        row = self.tableJabatan.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih baris di tabel!")
            return

        kd = self.tableJabatan.item(row, 0).text()
        if QMessageBox.question(self, "Konfirmasi", f"Hapus jabatan {kd}?") == QMessageBox.Yes:
            self.crud.hapus_jabatan(kd)
            self.muattabel()
            self.bersihkan_form()

    def bersihkan_form(self):
        self.lineKdJabatan.clear()
        self.lineNamaJabatan.clear()
        self.lineGajiPokok.clear()
        self.lineTunjangan.clear()
        self.linePotonganDefault.clear()

    def tampilkan_data_ke_form(self):
        row = self.tableJabatan.currentRow()
        if row < 0:
            return
        self.lineKdJabatan.setText(self.tableJabatan.item(row, 0).text())
        self.lineNamaJabatan.setText(self.tableJabatan.item(row, 1).text())
        self.lineGajiPokok.setText(self.tableJabatan.item(row, 2).text())
        self.lineTunjangan.setText(self.tableJabatan.item(row, 3).text())
        self.linePotonganDefault.setText(self.tableJabatan.item(row, 4).text())
