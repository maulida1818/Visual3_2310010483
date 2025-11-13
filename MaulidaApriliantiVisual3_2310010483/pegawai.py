# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Pegawai(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        self.ui = loader.load(QFile("pegawai.ui"), self)
        self.aksi = crud()
        self.tampilData()
        self.ui.btnSimpan.clicked.connect(self.simpan)
        self.ui.btnUbah.clicked.connect(self.ubah)
        self.ui.btnHapus.clicked.connect(self.hapus)
        self.ui.btnBersih.clicked.connect(self.bersih)

    def bersih(self):
        self.ui.editNIP.clear()
        self.ui.editNama.clear()
        self.ui.editTgl.clear()
        self.ui.comboGender.setCurrentIndex(0)
        self.ui.editJabatan.clear()
        self.ui.editPendidikan.clear()

    def simpan(self):
        if not self.ui.editNIP.text():
            QMessageBox.warning(self, "Error", "NIP Wajib Diisi")
            return
        self.aksi.simpanPegawai(
            self.ui.editNIP.text(), self.ui.editNama.text(), self.ui.editTgl.text(),
            self.ui.comboGender.currentText(), self.ui.editJabatan.text(), self.ui.editPendidikan.text()
        )
        self.tampilData()
        self.bersih()

    def ubah(self):
        self.aksi.ubahPegawai(
            self.ui.editNIP.text(), self.ui.editNama.text(), self.ui.editTgl.text(),
            self.ui.comboGender.currentText(), self.ui.editJabatan.text(), self.ui.editPendidikan.text()
        )
        self.tampilData()
        self.bersih()

    def hapus(self):
        self.aksi.hapusPegawai(self.ui.editNIP.text())
        self.tampilData()
        self.bersih()

    def tampilData(self):
        data = self.aksi.dataPegawai()
        self.ui.tabelPegawai.setRowCount(0)
        for i, row in enumerate(data):
            self.ui.tabelPegawai.insertRow(i)
            self.ui.tabelPegawai.setItem(i, 0, QTableWidgetItem(str(row['NIP'])))
            self.ui.tabelPegawai.setItem(i, 1, QTableWidgetItem(str(row['Nama_Lengkap'])))
            self.ui.tabelPegawai.setItem(i, 2, QTableWidgetItem(str(row['Tanggal_Lahir'])))
            self.ui.tabelPegawai.setItem(i, 3, QTableWidgetItem(str(row['Jenis_Kelamin'])))
            self.ui.tabelPegawai.setItem(i, 4, QTableWidgetItem(str(row['Jabatan'])))
            self.ui.tabelPegawai.setItem(i, 5, QTableWidgetItem(str(row['Pendidikan'])))
