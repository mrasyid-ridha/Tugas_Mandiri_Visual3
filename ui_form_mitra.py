# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form_mitra.ui'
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1052, 601)
        self.btnTambah = QPushButton(Form)
        self.btnTambah.setObjectName(u"btnTambah")
        self.btnTambah.setGeometry(QRect(150, 280, 93, 29))
        self.btnUbah = QPushButton(Form)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(310, 290, 93, 29))
        self.btnHapus = QPushButton(Form)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(460, 290, 93, 29))
        self.btnBersihkan = QPushButton(Form)
        self.btnBersihkan.setObjectName(u"btnBersihkan")
        self.btnBersihkan.setGeometry(QRect(600, 290, 93, 29))
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(70, 60, 63, 20))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(70, 110, 63, 20))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(70, 150, 63, 20))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(80, 210, 63, 20))
        self.lineNamaMitra = QLineEdit(Form)
        self.lineNamaMitra.setObjectName(u"lineNamaMitra")
        self.lineNamaMitra.setGeometry(QRect(180, 60, 113, 26))
        self.lineAlamat = QLineEdit(Form)
        self.lineAlamat.setObjectName(u"lineAlamat")
        self.lineAlamat.setGeometry(QRect(180, 110, 113, 26))
        self.lineKontak = QLineEdit(Form)
        self.lineKontak.setObjectName(u"lineKontak")
        self.lineKontak.setGeometry(QRect(180, 150, 113, 26))
        self.lineJenisKerjasama = QLineEdit(Form)
        self.lineJenisKerjasama.setObjectName(u"lineJenisKerjasama")
        self.lineJenisKerjasama.setGeometry(QRect(180, 200, 113, 26))
        self.tableMitra = QTableWidget(Form)
        if (self.tableMitra.columnCount() < 5):
            self.tableMitra.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableMitra.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableMitra.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableMitra.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableMitra.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableMitra.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tableMitra.setObjectName(u"tableMitra")
        self.tableMitra.setGeometry(QRect(420, 40, 256, 192))
        self.lineCari = QLineEdit(Form)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(510, 10, 113, 26))
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(750, 160, 93, 29))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnBersihkan.setText(QCoreApplication.translate("Form", u"Bersihkan", None))
        self.label.setText(QCoreApplication.translate("Form", u"Nama Mitra", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Kontak", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Jenis Kerjasama", None))
        ___qtablewidgetitem = self.tableMitra.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID", None));
        ___qtablewidgetitem1 = self.tableMitra.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Mitra", None));
        ___qtablewidgetitem2 = self.tableMitra.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Alamat", None));
        ___qtablewidgetitem3 = self.tableMitra.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Kontak", None));
        ___qtablewidgetitem4 = self.tableMitra.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Jenis Kerjasama", None));
        self.btnCari.setText(QCoreApplication.translate("Form", u"Cari", None))
    # retranslateUi

