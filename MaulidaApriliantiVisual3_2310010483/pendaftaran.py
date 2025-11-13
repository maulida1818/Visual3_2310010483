# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Pendaftaran(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("pendaftaran.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editID.clear()
        self.ui.editNoPerkara.clear()
        self.ui.editTgl.clear()
        self.ui.editJenis.clear()
        self.ui.editPihak.clear()
        self.ui.editFaktor.clear()
        self.ui.editNIP.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Error", "ID Pendaftaran Kosong")
            return
        self.aksi.simpanPendaftaran(
            self.ui.editID.text(), self.ui.editNoPerkara.text(), self.ui.editTgl.text(),
            self.ui.editJenis.text(), self.ui.editPihak.text(), self.ui.editFaktor.text(), self.ui.editNIP.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahPendaftaran(
            self.ui.editID.text(), self.ui.editNoPerkara.text(), self.ui.editTgl.text(),
            self.ui.editJenis.text(), self.ui.editPihak.text(), self.ui.editFaktor.text(), self.ui.editNIP.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusPendaftaran(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataPendaftaran()
        self.ui.tabelPendaftaran.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelPendaftaran.insertRow(i)
            self.ui.tabelPendaftaran.setItem(i, 0, QTableWidgetItem(str(row['ID_Pendaftaran'])))
            self.ui.tabelPendaftaran.setItem(i, 1, QTableWidgetItem(str(row['No_Perkaran'])))
            self.ui.tabelPendaftaran.setItem(i, 2, QTableWidgetItem(str(row['Tanggal_Daftar'])))
            self.ui.tabelPendaftaran.setItem(i, 3, QTableWidgetItem(str(row['Jenis_Perkaran'])))
            self.ui.tabelPendaftaran.setItem(i, 4, QTableWidgetItem(str(row['Nama_Pihak'])))
            self.ui.tabelPendaftaran.setItem(i, 5, QTableWidgetItem(str(row['Faktor_Penyebab'])))
            self.ui.tabelPendaftaran.setItem(i, 6, QTableWidgetItem(str(row['NIP'])))
