# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Putusan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("putusan.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editIDDaftar.clear()
        self.ui.editTgl.clear()
        self.ui.editJenis.clear()
        self.ui.editAmar.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Error", "ID Putusan Kosong")
            return
        self.aksi.simpanPutusan(
            self.ui.editID.text(), self.ui.editIDDaftar.text(), self.ui.editTgl.text(),
            self.ui.editJenis.text(), self.ui.editAmar.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahPutusan(
            self.ui.editID.text(), self.ui.editIDDaftar.text(), self.ui.editTgl.text(),
            self.ui.editJenis.text(), self.ui.editAmar.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusPutusan(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataPutusan()
        self.ui.tabelPutusan.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelPutusan.insertRow(i)
            self.ui.tabelPutusan.setItem(i, 0, QTableWidgetItem(str(row['ID_Putusan'])))
            self.ui.tabelPutusan.setItem(i, 1, QTableWidgetItem(str(row['ID_Pendaftaran'])))
            self.ui.tabelPutusan.setItem(i, 2, QTableWidgetItem(str(row['Tanggal_Putusan'])))
            self.ui.tabelPutusan.setItem(i, 3, QTableWidgetItem(str(row['Jenis_Putusan'])))
            self.ui.tabelPutusan.setItem(i, 4, QTableWidgetItem(str(row['Amar_Putusan'])))
