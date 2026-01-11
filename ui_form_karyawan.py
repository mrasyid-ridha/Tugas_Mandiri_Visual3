# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_karyawan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGroupBox, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableView, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(945, 594)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(10, 10, 911, 581))
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(50, 80, 111, 20))
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(50, 120, 111, 20))
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(50, 160, 111, 20))
        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(50, 200, 101, 20))
        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(50, 240, 101, 20))
        self.label_6 = QLabel(self.groupBox)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(50, 280, 101, 20))
        self.label_7 = QLabel(self.groupBox)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(50, 320, 101, 20))
        self.label_8 = QLabel(self.groupBox)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(50, 370, 101, 20))
        self.lineNik = QLineEdit(self.groupBox)
        self.lineNik.setObjectName(u"lineNik")
        self.lineNik.setGeometry(QRect(220, 80, 113, 26))
        self.lineNama = QLineEdit(self.groupBox)
        self.lineNama.setObjectName(u"lineNama")
        self.lineNama.setGeometry(QRect(220, 120, 113, 26))
        self.dateTglLahir = QLineEdit(self.groupBox)
        self.dateTglLahir.setObjectName(u"dateTglLahir")
        self.dateTglLahir.setGeometry(QRect(220, 200, 113, 26))
        self.lineAlamat = QLineEdit(self.groupBox)
        self.lineAlamat.setObjectName(u"lineAlamat")
        self.lineAlamat.setGeometry(QRect(220, 230, 113, 26))
        self.lineHp = QLineEdit(self.groupBox)
        self.lineHp.setObjectName(u"lineHp")
        self.lineHp.setGeometry(QRect(220, 270, 113, 26))
        self.lineRekening = QLineEdit(self.groupBox)
        self.lineRekening.setObjectName(u"lineRekening")
        self.lineRekening.setGeometry(QRect(230, 310, 113, 26))
        self.comboJk = QComboBox(self.groupBox)
        self.comboJk.addItem("")
        self.comboJk.addItem("")
        self.comboJk.setObjectName(u"comboJk")
        self.comboJk.setGeometry(QRect(220, 160, 111, 26))
        self.comboJabatan = QComboBox(self.groupBox)
        self.comboJabatan.setObjectName(u"comboJabatan")
        self.comboJabatan.setGeometry(QRect(230, 370, 101, 26))
        self.btnTambah = QPushButton(self.groupBox)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(40, 430, 93, 29))
        self.btnUbah = QPushButton(self.groupBox)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(200, 430, 93, 29))
        self.btnHapus = QPushButton(self.groupBox)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(350, 430, 93, 29))
        self.btnBersihkan = QPushButton(self.groupBox)
        self.btnBersihkan.setObjectName(u"btnBersihkan")
        self.btnBersihkan.setGeometry(QRect(500, 430, 93, 29))
        self.tableKaryawan = QTableView(self.groupBox)
        self.tableKaryawan.setObjectName(u"tableKaryawan")
        self.tableKaryawan.setGeometry(QRect(420, 80, 431, 291))
        self.lineCari = QLineEdit(self.groupBox)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(560, 40, 113, 26))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"Input Data Karyawan", None))
        self.label.setText(QCoreApplication.translate("Form", u"nik", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"nama_karyawan", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"jk", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"tgl_lahir", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"alamat", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"hp", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"rekening", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"jabatan", None))
        self.comboJk.setItemText(0, QCoreApplication.translate("Form", u"L", None))
        self.comboJk.setItemText(1, QCoreApplication.translate("Form", u"P", None))

        self.btnTambah.setText(QCoreApplication.translate("Form", u"TAMBAH", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"UBAH", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.btnBersihkan.setText(QCoreApplication.translate("Form", u"BERSIHKAN", None))
    # retranslateUi

