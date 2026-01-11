# crud_perkantoran.py
import mysql.connector
from PySide6.QtWidgets import QMessageBox
from datetime import date

class CrudPerkantoran:
    def __init__(self):
        try:
            self.koneksi = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",  # Ganti jika ada password
                database="perkantoran"
            )
            print("Koneksi berhasil ke db_perkantoran")
        except mysql.connector.Error as err:
            QMessageBox.critical(None, "Error Koneksi", f"Gagal koneksi:\n{err}")
            self.koneksi = None

    # ================= JABATAN =================
    def ambil_semua_jabatan(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("SELECT * FROM jabatan")
        data = cursor.fetchall()
        cursor.close()
        return data

    # ================= KARYAWAN =================
    def simpan_karyawan(self, nik, nama, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = """
            INSERT INTO karyawan
            (nik, nama_karyawan, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (nik, nama, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan))
        self.koneksi.commit()
        cursor.close()

    def ubah_karyawan(self, nik, nama, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = """
            UPDATE karyawan SET nama_karyawan=%s, jk=%s, tgl_lahir=%s, alamat=%s,
            hp=%s, rekening=%s, kd_jabatan=%s WHERE nik=%s
        """
        cursor.execute(sql, (nama, jk, tgl_lahir, alamat, hp, rekening, kd_jabatan, nik))
        self.koneksi.commit()
        cursor.close()

    def hapus_karyawan(self, nik):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        cursor.execute("DELETE FROM karyawan WHERE nik = %s", (nik,))
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_karyawan(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("""
            SELECT k.*, j.nama_jabatan
            FROM karyawan k
            LEFT JOIN jabatan j ON k.kd_jabatan = j.kd_jabatan
        """)
        data = cursor.fetchall()
        cursor.close()
        return data

    def ambil_semua_jabatan(self):
        if not self.koneksi:
            print("Koneksi DB gagal!")
            return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("SELECT * FROM jabatan")
        data = cursor.fetchall()
        print("Data jabatan dari DB:", data)  # ← tambahkan ini
        cursor.close()
        return data

    def simpan_jabatan(self, kd, nama, pokok, tunjangan, potongan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "INSERT INTO jabatan VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(sql, (kd, nama, pokok, tunjangan, potongan))
        self.koneksi.commit()
        cursor.close()

    def ubah_jabatan(self, kd, nama, pokok, tunjangan, potongan):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = """
            UPDATE jabatan SET nama_jabatan=%s, gaji_pokok=%s, tunjangan=%s, potongan_default=%s
            WHERE kd_jabatan=%s
        """
        cursor.execute(sql, (nama, pokok, tunjangan, potongan, kd))
        self.koneksi.commit()
        cursor.close()

    def hapus_jabatan(self, kd):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        cursor.execute("DELETE FROM jabatan WHERE kd_jabatan = %s", (kd,))
        self.koneksi.commit()
        cursor.close()

    def simpan_mitra(self, nama, alamat, kontak, kerjasama):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = "INSERT INTO mitra (nama_mitra, alamat, kontak, jenis_kerjasama) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nama, alamat, kontak, kerjasama))
        self.koneksi.commit()
        cursor.close()

    def ubah_mitra(self, id_mitra, nama, alamat, kontak, kerjasama):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        sql = """
        UPDATE mitra SET nama_mitra=%s, alamat=%s, kontak=%s, jenis_kerjasama=%s
        WHERE id_mitra=%s
        """
        cursor.execute(sql, (nama, alamat, kontak, kerjasama, id_mitra))
        self.koneksi.commit()
        cursor.close()

    def hapus_mitra(self, id_mitra):
        if not self.koneksi: return
        cursor = self.koneksi.cursor()
        cursor.execute("DELETE FROM mitra WHERE id_mitra = %s", (id_mitra,))
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_mitra(self):
        if not self.koneksi: return []
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("SELECT * FROM mitra")
        data = cursor.fetchall()
        cursor.close()
        return data
