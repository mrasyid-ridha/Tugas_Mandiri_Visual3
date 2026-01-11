# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionKaryawan = QAction(MainWindow)
        self.actionKaryawan.setObjectName(u"actionKaryawan")
        self.actionJabatan = QAction(MainWindow)
        self.actionJabatan.setObjectName(u"actionJabatan")
        self.actionMitra = QAction(MainWindow)
        self.actionMitra.setObjectName(u"actionMitra")
        self.actionInput_Perhitungan_Gaji = QAction(MainWindow)
        self.actionInput_Perhitungan_Gaji.setObjectName(u"actionInput_Perhitungan_Gaji")
        self.actionExit = QAction(MainWindow)
        self.actionExit.setObjectName(u"actionExit")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 26))
        self.menuMaster_Data = QMenu(self.menubar)
        self.menuMaster_Data.setObjectName(u"menuMaster_Data")
        self.menuTransaksi = QMenu(self.menubar)
        self.menuTransaksi.setObjectName(u"menuTransaksi")
        self.menuKeluar = QMenu(self.menubar)
        self.menuKeluar.setObjectName(u"menuKeluar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMaster_Data.menuAction())
        self.menubar.addAction(self.menuTransaksi.menuAction())
        self.menubar.addAction(self.menuKeluar.menuAction())
        self.menuMaster_Data.addAction(self.actionKaryawan)
        self.menuMaster_Data.addAction(self.actionJabatan)
        self.menuMaster_Data.addAction(self.actionMitra)
        self.menuTransaksi.addAction(self.actionInput_Perhitungan_Gaji)
        self.menuKeluar.addAction(self.actionExit)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionKaryawan.setText(QCoreApplication.translate("MainWindow", u"Data Karyawan", None))
        self.actionJabatan.setText(QCoreApplication.translate("MainWindow", u"Data Jabatan", None))
        self.actionMitra.setText(QCoreApplication.translate("MainWindow", u"Data Mitra", None))
        self.actionInput_Perhitungan_Gaji.setText(QCoreApplication.translate("MainWindow", u"Input Perhitungan Gaji", None))
        self.actionExit.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.menuMaster_Data.setTitle(QCoreApplication.translate("MainWindow", u"Master Data", None))
        self.menuTransaksi.setTitle(QCoreApplication.translate("MainWindow", u"Transaksi", None))
        self.menuKeluar.setTitle(QCoreApplication.translate("MainWindow", u"Keluar", None))
    # retranslateUi

