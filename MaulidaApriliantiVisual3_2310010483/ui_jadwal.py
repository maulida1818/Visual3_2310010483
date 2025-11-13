# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jadwal.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_FormJadwal(object):
    def setupUi(self, FormJadwal):
        if not FormJadwal.objectName():
            FormJadwal.setObjectName(u"FormJadwal")
        FormJadwal.resize(650, 500)
        self.formLayoutWidget = QWidget(FormJadwal)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 450, 160))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.l1 = QLabel(self.formLayoutWidget)
        self.l1.setObjectName(u"l1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.l1)

        self.editID = QLineEdit(self.formLayoutWidget)
        self.editID.setObjectName(u"editID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editID)

        self.l2 = QLabel(self.formLayoutWidget)
        self.l2.setObjectName(u"l2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.l2)

        self.editIDDaftar = QLineEdit(self.formLayoutWidget)
        self.editIDDaftar.setObjectName(u"editIDDaftar")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editIDDaftar)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editTgl = QLineEdit(self.formLayoutWidget)
        self.editTgl.setObjectName(u"editTgl")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editTgl)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.editHakim = QLineEdit(self.formLayoutWidget)
        self.editHakim.setObjectName(u"editHakim")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editHakim)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editAgenda = QLineEdit(self.formLayoutWidget)
        self.editAgenda.setObjectName(u"editAgenda")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editAgenda)

        self.btnSimpan = QPushButton(FormJadwal)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 200, 90, 29))
        self.btnHapus = QPushButton(FormJadwal)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 200, 90, 29))
        self.btnUbah = QPushButton(FormJadwal)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 200, 90, 29))
        self.btnBersih = QPushButton(FormJadwal)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 200, 90, 29))
        self.tabelJadwal = QTableWidget(FormJadwal)
        if (self.tabelJadwal.columnCount() < 5):
            self.tabelJadwal.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelJadwal.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelJadwal.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelJadwal.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelJadwal.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelJadwal.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelJadwal.setObjectName(u"tabelJadwal")
        self.tabelJadwal.setGeometry(QRect(50, 250, 550, 200))

        self.retranslateUi(FormJadwal)

        QMetaObject.connectSlotsByName(FormJadwal)
    # setupUi

    def retranslateUi(self, FormJadwal):
        FormJadwal.setWindowTitle(QCoreApplication.translate("FormJadwal", u"Jadwal Sidang", None))
        self.l1.setText(QCoreApplication.translate("FormJadwal", u"ID Jadwal", None))
        self.l2.setText(QCoreApplication.translate("FormJadwal", u"ID Pendaftaran", None))
        self.l3.setText(QCoreApplication.translate("FormJadwal", u"Tanggal Sidang", None))
        self.l4.setText(QCoreApplication.translate("FormJadwal", u"Hakim Majelis", None))
        self.l5.setText(QCoreApplication.translate("FormJadwal", u"Agenda", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormJadwal", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormJadwal", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormJadwal", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormJadwal", u"Bersih", None))
        ___qtablewidgetitem = self.tabelJadwal.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormJadwal", u"ID Jadwal", None));
        ___qtablewidgetitem1 = self.tabelJadwal.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormJadwal", u"ID Daftar", None));
        ___qtablewidgetitem2 = self.tabelJadwal.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormJadwal", u"Tanggal", None));
        ___qtablewidgetitem3 = self.tabelJadwal.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormJadwal", u"Hakim", None));
        ___qtablewidgetitem4 = self.tabelJadwal.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormJadwal", u"Agenda", None));
    # retranslateUi

