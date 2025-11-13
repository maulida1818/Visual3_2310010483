# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'putusan.ui'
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

class Ui_FormPutusan(object):
    def setupUi(self, FormPutusan):
        if not FormPutusan.objectName():
            FormPutusan.setObjectName(u"FormPutusan")
        FormPutusan.resize(650, 500)
        self.formLayoutWidget = QWidget(FormPutusan)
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

        self.editJenis = QLineEdit(self.formLayoutWidget)
        self.editJenis.setObjectName(u"editJenis")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editJenis)

        self.l5 = QLabel(self.formLayoutWidget)
        self.l5.setObjectName(u"l5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.l5)

        self.editAmar = QLineEdit(self.formLayoutWidget)
        self.editAmar.setObjectName(u"editAmar")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editAmar)

        self.btnSimpan = QPushButton(FormPutusan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 200, 90, 29))
        self.btnHapus = QPushButton(FormPutusan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 200, 90, 29))
        self.btnUbah = QPushButton(FormPutusan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 200, 90, 29))
        self.btnBersih = QPushButton(FormPutusan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 200, 90, 29))
        self.tabelPutusan = QTableWidget(FormPutusan)
        if (self.tabelPutusan.columnCount() < 5):
            self.tabelPutusan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPutusan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPutusan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPutusan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPutusan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPutusan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelPutusan.setObjectName(u"tabelPutusan")
        self.tabelPutusan.setGeometry(QRect(50, 250, 550, 200))

        self.retranslateUi(FormPutusan)

        QMetaObject.connectSlotsByName(FormPutusan)
    # setupUi

    def retranslateUi(self, FormPutusan):
        FormPutusan.setWindowTitle(QCoreApplication.translate("FormPutusan", u"Putusan Perkara", None))
        self.l1.setText(QCoreApplication.translate("FormPutusan", u"ID Putusan", None))
        self.l2.setText(QCoreApplication.translate("FormPutusan", u"ID Pendaftaran", None))
        self.l3.setText(QCoreApplication.translate("FormPutusan", u"Tanggal Putusan", None))
        self.l4.setText(QCoreApplication.translate("FormPutusan", u"Jenis Putusan", None))
        self.l5.setText(QCoreApplication.translate("FormPutusan", u"Amar Putusan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPutusan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPutusan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPutusan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPutusan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPutusan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPutusan", u"ID Putusan", None));
        ___qtablewidgetitem1 = self.tabelPutusan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPutusan", u"ID Daftar", None));
        ___qtablewidgetitem2 = self.tabelPutusan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPutusan", u"Tanggal", None));
        ___qtablewidgetitem3 = self.tabelPutusan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPutusan", u"Jenis", None));
        ___qtablewidgetitem4 = self.tabelPutusan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPutusan", u"Amar", None));
    # retranslateUi

