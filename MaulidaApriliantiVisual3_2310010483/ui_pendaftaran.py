# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pendaftaran.ui'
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

class Ui_FormPendaftaran(object):
    def setupUi(self, FormPendaftaran):
        if not FormPendaftaran.objectName():
            FormPendaftaran.setObjectName(u"FormPendaftaran")
        FormPendaftaran.resize(750, 600)
        self.formLayoutWidget = QWidget(FormPendaftaran)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 450, 220))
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

        self.editNoPerkara = QLineEdit(self.formLayoutWidget)
        self.editNoPerkara.setObjectName(u"editNoPerkara")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNoPerkara)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editTgl = QLineEdit(self.formLayoutWidget)
        self.editTgl.setObjectName(u"editTgl")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editTgl)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.editJenis = QLineEdit(self.formLayoutWidget)
        self.editJenis.setObjectName(u"editJenis")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editJenis)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editPihak = QLineEdit(self.formLayoutWidget)
        self.editPihak.setObjectName(u"editPihak")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editPihak)

        self.l6 = QLabel(self.formLayoutWidget)
        self.l6.setObjectName(u"l6")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.l6)

        self.editFaktor = QLineEdit(self.formLayoutWidget)
        self.editFaktor.setObjectName(u"editFaktor")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.editFaktor)

        self.l7 = QLabel(self.formLayoutWidget)
        self.l7.setObjectName(u"l7")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.l7)

        self.editNIP = QLineEdit(self.formLayoutWidget)
        self.editNIP.setObjectName(u"editNIP")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.editNIP)

        self.btnSimpan = QPushButton(FormPendaftaran)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 260, 90, 29))
        self.btnHapus = QPushButton(FormPendaftaran)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 260, 90, 29))
        self.btnUbah = QPushButton(FormPendaftaran)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 260, 90, 29))
        self.btnBersih = QPushButton(FormPendaftaran)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 260, 90, 29))
        self.tabelPendaftaran = QTableWidget(FormPendaftaran)
        if (self.tabelPendaftaran.columnCount() < 7):
            self.tabelPendaftaran.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.tabelPendaftaran.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.tabelPendaftaran.setObjectName(u"tabelPendaftaran")
        self.tabelPendaftaran.setGeometry(QRect(50, 310, 650, 250))

        self.retranslateUi(FormPendaftaran)

        QMetaObject.connectSlotsByName(FormPendaftaran)
    # setupUi

    def retranslateUi(self, FormPendaftaran):
        FormPendaftaran.setWindowTitle(QCoreApplication.translate("FormPendaftaran", u"Data Pendaftaran Perkara", None))
        self.l1.setText(QCoreApplication.translate("FormPendaftaran", u"ID Pendaftaran", None))
        self.l2.setText(QCoreApplication.translate("FormPendaftaran", u"No Perkara", None))
        self.l3.setText(QCoreApplication.translate("FormPendaftaran", u"Tgl Daftar", None))
        self.l4.setText(QCoreApplication.translate("FormPendaftaran", u"Jenis Perkara", None))
        self.l5.setText(QCoreApplication.translate("FormPendaftaran", u"Nama Pihak", None))
        self.l6.setText(QCoreApplication.translate("FormPendaftaran", u"Faktor Penyebab", None))
        self.l7.setText(QCoreApplication.translate("FormPendaftaran", u"NIP Petugas", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPendaftaran", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPendaftaran", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPendaftaran", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPendaftaran", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPendaftaran.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPendaftaran", u"ID", None));
        ___qtablewidgetitem1 = self.tabelPendaftaran.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPendaftaran", u"No Perkara", None));
        ___qtablewidgetitem2 = self.tabelPendaftaran.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPendaftaran", u"Tgl Daftar", None));
        ___qtablewidgetitem3 = self.tabelPendaftaran.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPendaftaran", u"Jenis", None));
        ___qtablewidgetitem4 = self.tabelPendaftaran.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPendaftaran", u"Pihak", None));
        ___qtablewidgetitem5 = self.tabelPendaftaran.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("FormPendaftaran", u"Faktor", None));
        ___qtablewidgetitem6 = self.tabelPendaftaran.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("FormPendaftaran", u"NIP", None));
    # retranslateUi

