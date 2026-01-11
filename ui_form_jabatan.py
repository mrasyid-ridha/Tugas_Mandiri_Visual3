# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_jabatan.ui'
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(956, 613)
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(20, 30, 791, 531))
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(90, 60, 63, 20))
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(80, 120, 63, 20))
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(80, 180, 63, 20))
        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(80, 230, 63, 20))
        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(70, 290, 63, 20))
        self.kd_jabatan = QLineEdit(self.groupBox)
        self.kd_jabatan.setObjectName(u"kd_jabatan")
        self.kd_jabatan.setGeometry(QRect(240, 60, 113, 26))
        self.nama_jabatan = QLineEdit(self.groupBox)
        self.nama_jabatan.setObjectName(u"nama_jabatan")
        self.nama_jabatan.setGeometry(QRect(240, 130, 113, 26))
        self.gaji_pokok = QLineEdit(self.groupBox)
        self.gaji_pokok.setObjectName(u"gaji_pokok")
        self.gaji_pokok.setGeometry(QRect(240, 180, 113, 26))
        self.tunjangan = QLineEdit(self.groupBox)
        self.tunjangan.setObjectName(u"tunjangan")
        self.tunjangan.setGeometry(QRect(240, 230, 113, 26))
        self.potongan_default = QLineEdit(self.groupBox)
        self.potongan_default.setObjectName(u"potongan_default")
        self.potongan_default.setGeometry(QRect(240, 290, 113, 26))
        self.btnTambah = QPushButton(self.groupBox)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(80, 380, 93, 29))
        self.btnUbah = QPushButton(self.groupBox)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(230, 380, 93, 29))
        self.btnHapus = QPushButton(self.groupBox)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(390, 370, 93, 29))
        self.btnBersihkan = QPushButton(self.groupBox)
        self.btnBersihkan.setObjectName(u"btnBersihkan")
        self.btnBersihkan.setGeometry(QRect(530, 370, 93, 29))
        self.tableJabatan = QTableWidget(self.groupBox)
        if (self.tableJabatan.columnCount() < 5):
            self.tableJabatan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableJabatan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableJabatan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableJabatan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableJabatan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableJabatan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableJabatan.setObjectName(u"tableJabatan")
        self.tableJabatan.setGeometry(QRect(460, 50, 256, 192))
        self.lineCari = QLineEdit(self.groupBox)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(510, 10, 113, 26))
        self.btnCari = QPushButton(self.groupBox)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(490, 280, 93, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"GroupBox", None))
        self.label.setText(QCoreApplication.translate("Form", u"kode_jabatan", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"nama jabatan", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"gaji pokok", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"tunjangan", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"potongan", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnBersihkan.setText(QCoreApplication.translate("Form", u"Bersihkan", None))
        ___qtablewidgetitem = self.tableJabatan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Kode", None));
        ___qtablewidgetitem1 = self.tableJabatan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Jabatan", None));
        ___qtablewidgetitem2 = self.tableJabatan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Gaji Pokok", None));
        ___qtablewidgetitem3 = self.tableJabatan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Tunjangan", None));
        ___qtablewidgetitem4 = self.tableJabatan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Potongan Default", None));
        self.btnCari.setText(QCoreApplication.translate("Form", u"Cari", None))
    # retranslateUi

