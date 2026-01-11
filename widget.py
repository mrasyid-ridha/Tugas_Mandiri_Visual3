# widget.py - Versi lengkap, indentasi benar, dan aman (Januari 2026)
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud_perkantoran import CrudPerkantoran
from form_karyawan import FormKaryawan
from form_jabatan import FormJabatan  # Pastikan file ini ada di folder yang sama
from form_mitra import FormMitra

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        # Load form.ui
        file = QFile("form.ui")
        file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.ui = loader.load(file, self)
        file.close()

        if not self.ui:
            print("Error: Gagal memuat form.ui!")
            sys.exit(1)

        self.setLayout(self.ui.layout())
        self.resize(1000, 650)
        self.setWindowTitle("CRUD Perkantoran - Sistem Administrasi")

        # Instance CRUD
        self.crud = CrudPerkantoran()

        # Koneksi menu dengan try-except (indentasi konsisten 8 spasi)
        try:
            self.ui.actionKaryawan.triggered.connect(self.buka_form_karyawan)
        except AttributeError:
            print("Warning: actionKaryawan tidak ditemukan di form.ui. Cek objectName di Qt Designer.")

        try:
            self.ui.actionJabatan.triggered.connect(self.buka_form_jabatan)
        except AttributeError:
            print("Warning: actionJabatan tidak ditemukan di form.ui. Tambahkan menu Jabatan di Qt Designer!")

        try:
            self.ui.actionMitra.triggered.connect(self.buka_form_mitra)
        except AttributeError:
            print("Warning: actionMitra tidak ditemukan di form.ui. Tambahkan menu Mitra di Qt Designer!")

        try:
            self.ui.actionKeluar.triggered.connect(self.keluar)
        except AttributeError:
            print("Warning: actionKeluar tidak ditemukan.")

    def buka_form_karyawan(self):
        try:
            self.form_karyawan = FormKaryawan(self.crud, self)
            self.form_karyawan.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal buka form karyawan:\n{str(e)}")

    def buka_form_jabatan(self):
        try:
            self.form_jabatan = FormJabatan(self.crud, self)
            self.form_jabatan.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal buka form jabatan:\n{str(e)}")

    def buka_form_mitra(self):
        try:
            self.form_mitra = FormMitra(self.crud, self)
            self.form_mitra.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal buka form mitra:\n{str(e)}")

    def keluar(self):
        reply = QMessageBox.question(
            self, "Keluar",
            "Yakin ingin keluar dari aplikasi?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            QApplication.quit()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
