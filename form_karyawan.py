# form_karyawan.py (versi manual tanpa pyside6-uic)
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QComboBox, QDateEdit, QTableWidget, QTableWidgetItem, QPushButton,
    QMessageBox
)
from PySide6.QtCore import QDate
from datetime import date
from crud_perkantoran import CrudPerkantoran

class FormKaryawan(QDialog):
    def __init__(self, crud: CrudPerkantoran, parent=None):
        super().__init__(parent)
        self.crud = crud
        self.setWindowTitle("Data Karyawan")
        self.resize(900, 600)

        layout = QVBoxLayout(self)

        # Form input
        form_layout = QFormLayout()
        self.lineNik = QLineEdit()
        self.lineNama = QLineEdit()
        self.comboJk = QComboBox()
        self.comboJk.addItems(["L", "P"])
        self.dateTglLahir = QDateEdit()
        self.dateTglLahir.setCalendarPopup(True)
        self.dateTglLahir.setDate(date.today())
        self.lineAlamat = QLineEdit()
        self.lineHp = QLineEdit()
        self.lineRekening = QLineEdit()
        self.comboJabatan = QComboBox()

        form_layout.addRow("NIK:", self.lineNik)
        form_layout.addRow("Nama:", self.lineNama)
        form_layout.addRow("JK:", self.comboJk)
        form_layout.addRow("Tgl Lahir:", self.dateTglLahir)
        form_layout.addRow("Alamat:", self.lineAlamat)
        form_layout.addRow("HP:", self.lineHp)
        form_layout.addRow("Rekening:", self.lineRekening)
        form_layout.addRow("Jabatan:", self.comboJabatan)

        layout.addLayout(form_layout)

        # Tombol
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

        # Tabel
        self.tableKaryawan = QTableWidget()
        self.tableKaryawan.setColumnCount(8)
        self.tableKaryawan.setHorizontalHeaderLabels([
            "NIK", "Nama", "JK", "Tgl Lahir", "Alamat", "HP", "Rekening", "Jabatan"
        ])
        layout.addWidget(self.tableKaryawan)

        # Event
        self.btnTambah.clicked.connect(self.tambah_karyawan)
        self.btnUbah.clicked.connect(self.ubah_karyawan)
        self.btnHapus.clicked.connect(self.hapus_karyawan)
        self.btnBersihkan.clicked.connect(self.bersihkan_form)
        self.tableKaryawan.clicked.connect(self.tampilkan_data_ke_form)

        # Load awal
        self.isi_combo_jabatan()
        self.muattabel()

    def isi_combo_jabatan(self):
        self.comboJabatan.clear()
        jabatan_list = self.crud.ambil_semua_jabatan()
        for jab in jabatan_list:
            self.comboJabatan.addItem(jab['nama_jabatan'], jab['kd_jabatan'])

    def muattabel(self):
        data = self.crud.ambil_semua_karyawan()
        self.tableKaryawan.setRowCount(len(data))
        for row_idx, row in enumerate(data):
            self.tableKaryawan.setItem(row_idx, 0, QTableWidgetItem(str(row['nik'])))
            self.tableKaryawan.setItem(row_idx, 1, QTableWidgetItem(row['nama_karyawan']))
            self.tableKaryawan.setItem(row_idx, 2, QTableWidgetItem(row['jk']))
            self.tableKaryawan.setItem(row_idx, 3, QTableWidgetItem(str(row['tgl_lahir'])))
            self.tableKaryawan.setItem(row_idx, 4, QTableWidgetItem(row['alamat']))
            self.tableKaryawan.setItem(row_idx, 5, QTableWidgetItem(row['hp']))
            self.tableKaryawan.setItem(row_idx, 6, QTableWidgetItem(row['rekening']))
            self.tableKaryawan.setItem(row_idx, 7, QTableWidgetItem(row.get('nama_jabatan', '')))
        self.tableKaryawan.resizeColumnsToContents()

    def tambah_karyawan(self):
        nik = self.lineNik.text().strip()
        nama = self.lineNama.text().strip()
        jk = self.comboJk.currentText()
        tgl_lahir = self.dateTglLahir.date().toString("yyyy-MM-dd")
        alamat = self.lineAlamat.text().strip()
        hp = self.lineHp.text().strip()
        rekening = self.lineRekening.text().strip()
        kd_jabatan = self.comboJabatan.currentData()

        if not all([nik, nama, kd_jabatan]):
            QMessageBox.warning(self, "Peringatan", "NIK, Nama, Jabatan wajib diisi!")
            return

        self.crud.simpan_karyawan(nik, nama, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan)
        QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan!")
        self.muattabel()
        self.bersihkan_form()

    def ubah_karyawan(self):
        nik = self.lineNik.text().strip()
        if not nik:
            QMessageBox.warning(self, "Peringatan", "Pilih data dari tabel!")
            return

        nama = self.lineNama.text().strip()
        jk = self.comboJk.currentText()
        tgl_lahir = self.dateTglLahir.date().toString("yyyy-MM-dd")
        alamat = self.lineAlamat.text().strip()
        hp = self.lineHp.text().strip()
        rekening = self.lineRekening.text().strip()
        kd_jabatan = self.comboJabatan.currentData()

        self.crud.ubah_karyawan(nik, nama, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan)
        QMessageBox.information(self, "Sukses", "Data berhasil diubah!")
        self.muattabel()
        self.bersihkan_form()

    def hapus_karyawan(self):
        row = self.tableKaryawan.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih baris di tabel!")
            return

        nik = self.tableKaryawan.item(row, 0).text()
        if QMessageBox.question(self, "Konfirmasi", f"Hapus NIK {nik}?") == QMessageBox.Yes:
            self.crud.hapus_karyawan(int(nik))
            self.muattabel()

    def bersihkan_form(self):
        self.lineNik.clear()
        self.lineNama.clear()
        self.comboJk.setCurrentIndex(0)
        self.dateTglLahir.setDate(date.today())
        self.lineAlamat.clear()
        self.lineHp.clear()
        self.lineRekening.clear()
        self.comboJabatan.setCurrentIndex(0)

    def tampilkan_data_ke_form(self):
        row = self.tableKaryawan.currentRow()
        if row < 0:
            return
        self.lineNik.setText(self.tableKaryawan.item(row, 0).text())
        self.lineNama.setText(self.tableKaryawan.item(row, 1).text())
        self.comboJk.setCurrentText(self.tableKaryawan.item(row, 2).text())
        tgl_str = self.tableKaryawan.item(row, 3).text()
        if tgl_str:
            tgl = QDate.fromString(tgl_str, "yyyy-MM-dd")
            self.dateTglLahir.setDate(tgl)
        self.lineAlamat.setText(self.tableKaryawan.item(row, 4).text())
        self.lineHp.setText(self.tableKaryawan.item(row, 5).text())
        self.lineRekening.setText(self.tableKaryawan.item(row, 6).text())
        nama_jab = self.tableKaryawan.item(row, 7).text()
        idx = self.comboJabatan.findText(nama_jab)
        if idx >= 0:
            self.comboJabatan.setCurrentIndex(idx)
