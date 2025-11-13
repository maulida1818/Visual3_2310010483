# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Jadwal(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("jadwal.ui"), self)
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
        self.ui.editHakim.clear()
        self.ui.editAgenda.clear()

    def simpan(self):
        if not self.ui.editID.text():
            QMessageBox.warning(self, "Error", "ID Jadwal Kosong")
            return
        self.aksi.simpanJadwal(
            self.ui.editID.text(), self.ui.editIDDaftar.text(), self.ui.editTgl.text(),
            self.ui.editHakim.text(), self.ui.editAgenda.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahJadwal(
            self.ui.editID.text(), self.ui.editIDDaftar.text(), self.ui.editTgl.text(),
            self.ui.editHakim.text(), self.ui.editAgenda.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusJadwal(self.ui.editID.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataJadwal()
        self.ui.tabelJadwal.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelJadwal.insertRow(i)
            self.ui.tabelJadwal.setItem(i, 0, QTableWidgetItem(str(row['ID_Jadwal'])))
            self.ui.tabelJadwal.setItem(i, 1, QTableWidgetItem(str(row['ID_Pendaftaran'])))
            self.ui.tabelJadwal.setItem(i, 2, QTableWidgetItem(str(row['Tanggal_Sidang'])))
            self.ui.tabelJadwal.setItem(i, 3, QTableWidgetItem(str(row['Hakim_Majelis'])))
            self.ui.tabelJadwal.setItem(i, 4, QTableWidgetItem(str(row['Agenda'])))
