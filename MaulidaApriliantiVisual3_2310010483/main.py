# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

from pegawai import Pegawai
from pendaftaran import Pendaftaran
from jadwal import Jadwal
from putusan import Putusan

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        self.ui = loader.load(QFile("main.ui"), self)

        self.ui.actionPegawai.triggered.connect(self.buka_pegawai)
        self.ui.actionPendaftaran.triggered.connect(self.buka_pendaftaran)
        self.ui.actionJadwal.triggered.connect(self.buka_jadwal)
        self.ui.actionPutusan.triggered.connect(self.buka_putusan)

    def buka_pegawai(self):
        self.window_pegawai = Pegawai()
        self.window_pegawai.show()

    def buka_pendaftaran(self):
        self.window_pendaftaran = Pendaftaran()
        self.window_pendaftaran.show()

    def buka_jadwal(self):
        self.window_jadwal = Jadwal()
        self.window_jadwal.show()

    def buka_putusan(self):
        self.window_putusan = Putusan()
        self.window_putusan.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.ui.show()
    sys.exit(app.exec())
