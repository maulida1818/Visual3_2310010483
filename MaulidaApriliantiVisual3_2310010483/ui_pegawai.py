# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pegawai.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_FormPegawai(object):
    def setupUi(self, FormPegawai):
        if not FormPegawai.objectName():
            FormPegawai.setObjectName(u"FormPegawai")
        FormPegawai.resize(700, 550)
        self.formLayoutWidget = QWidget(FormPegawai)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 450, 200))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.l1 = QLabel(self.formLayoutWidget)
        self.l1.setObjectName(u"l1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.l1)

        self.editNIP = QLineEdit(self.formLayoutWidget)
        self.editNIP.setObjectName(u"editNIP")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editNIP)

        self.l2 = QLabel(self.formLayoutWidget)
        self.l2.setObjectName(u"l2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.l2)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.l3 = QLabel(self.formLayoutWidget)
        self.l3.setObjectName(u"l3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.l3)

        self.editTgl = QLineEdit(self.formLayoutWidget)
        self.editTgl.setObjectName(u"editTgl")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editTgl)

        self.l4 = QLabel(self.formLayoutWidget)
        self.l4.setObjectName(u"l4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.l4)

        self.comboGender = QComboBox(self.formLayoutWidget)
        self.comboGender.addItem("")
        self.comboGender.addItem("")
        self.comboGender.setObjectName(u"comboGender")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.comboGender)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editJabatan = QLineEdit(self.formLayoutWidget)
        self.editJabatan.setObjectName(u"editJabatan")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editJabatan)

        self.l6 = QLabel(self.formLayoutWidget)
        self.l6.setObjectName(u"l6")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.l6)

        self.editPendidikan = QLineEdit(self.formLayoutWidget)
        self.editPendidikan.setObjectName(u"editPendidikan")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.editPendidikan)

        self.btnSimpan = QPushButton(FormPegawai)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 230, 90, 29))
        self.btnHapus = QPushButton(FormPegawai)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 230, 90, 29))
        self.btnUbah = QPushButton(FormPegawai)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 230, 90, 29))
        self.btnBersih = QPushButton(FormPegawai)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 230, 90, 29))
        self.tabelPegawai = QTableWidget(FormPegawai)
        if (self.tabelPegawai.columnCount() < 6):
            self.tabelPegawai.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabelPegawai.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tabelPegawai.setObjectName(u"tabelPegawai")
        self.tabelPegawai.setGeometry(QRect(50, 280, 600, 250))

        self.retranslateUi(FormPegawai)

        QMetaObject.connectSlotsByName(FormPegawai)
    # setupUi

    def retranslateUi(self, FormPegawai):
        FormPegawai.setWindowTitle(QCoreApplication.translate("FormPegawai", u"Data Pegawai", None))
        self.l1.setText(QCoreApplication.translate("FormPegawai", u"NIP", None))
        self.l2.setText(QCoreApplication.translate("FormPegawai", u"Nama Lengkap", None))
        self.l3.setText(QCoreApplication.translate("FormPegawai", u"Tanggal Lahir", None))
        self.l4.setText(QCoreApplication.translate("FormPegawai", u"Jenis Kelamin", None))
        self.comboGender.setItemText(0, QCoreApplication.translate("FormPegawai", u"Laki-laki", None))
        self.comboGender.setItemText(1, QCoreApplication.translate("FormPegawai", u"Perempuan", None))

        self.l5.setText(QCoreApplication.translate("FormPegawai", u"Jabatan", None))
        self.l6.setText(QCoreApplication.translate("FormPegawai", u"Pendidikan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPegawai", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPegawai", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPegawai", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPegawai", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPegawai.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPegawai", u"NIP", None));
        ___qtablewidgetitem1 = self.tabelPegawai.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPegawai", u"Nama", None));
        ___qtablewidgetitem2 = self.tabelPegawai.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPegawai", u"Tgl Lahir", None));
        ___qtablewidgetitem3 = self.tabelPegawai.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPegawai", u"Gender", None));
        ___qtablewidgetitem4 = self.tabelPegawai.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPegawai", u"Jabatan", None));
        ___qtablewidgetitem5 = self.tabelPegawai.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("FormPegawai", u"Pendidikan", None));
    # retranslateUi

