# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenu,
    QMenuBar, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionPegawai = QAction(MainWindow)
        self.actionPegawai.setObjectName(u"actionPegawai")
        self.actionPendaftaran = QAction(MainWindow)
        self.actionPendaftaran.setObjectName(u"actionPendaftaran")
        self.actionJadwal = QAction(MainWindow)
        self.actionJadwal.setObjectName(u"actionJadwal")
        self.actionPutusan = QAction(MainWindow)
        self.actionPutusan.setObjectName(u"actionPutusan")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.labelTitle = QLabel(self.centralwidget)
        self.labelTitle.setObjectName(u"labelTitle")
        font = QFont()
        font.setPointSize(24)
        font.setBold(True)
        self.labelTitle.setFont(font)
        self.labelTitle.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.labelTitle)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        self.menuMaster = QMenu(self.menubar)
        self.menuMaster.setObjectName(u"menuMaster")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMaster.menuAction())
        self.menuMaster.addAction(self.actionPegawai)
        self.menuMaster.addAction(self.actionPendaftaran)
        self.menuMaster.addAction(self.actionJadwal)
        self.menuMaster.addAction(self.actionPutusan)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Sistem Informasi Perkara", None))
        self.actionPegawai.setText(QCoreApplication.translate("MainWindow", u"Data Pegawai", None))
        self.actionPendaftaran.setText(QCoreApplication.translate("MainWindow", u"Data Pendaftaran", None))
        self.actionJadwal.setText(QCoreApplication.translate("MainWindow", u"Jadwal Sidang", None))
        self.actionPutusan.setText(QCoreApplication.translate("MainWindow", u"Putusan", None))
        self.labelTitle.setText(QCoreApplication.translate("MainWindow", u"APLIKASI SISTEM PERKARA", None))
        self.menuMaster.setTitle(QCoreApplication.translate("MainWindow", u"Menu Master", None))
    # retranslateUi

