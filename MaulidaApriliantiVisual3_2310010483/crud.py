# This Python file uses the following encoding: utf-8
import mysql.connector

class crud:
    def __init__(self):
        self.koneksiDB = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='sistemperkara'
        )

    def simpanPegawai(self, nip, nama, tgl_lahir, gender, jabatan, pendidikan):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO pegawai (NIP, Nama_Lengkap, Tanggal_Lahir, Jenis_Kelamin, Jabatan, Pendidikan) VALUES (%s,%s,%s,%s,%s,%s)"
        val = (nip, nama, tgl_lahir, gender, jabatan, pendidikan)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahPegawai(self, nip, nama, tgl_lahir, gender, jabatan, pendidikan):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE pegawai SET Nama_Lengkap=%s, Tanggal_Lahir=%s, Jenis_Kelamin=%s, Jabatan=%s, Pendidikan=%s WHERE NIP=%s"
        val = (nama, tgl_lahir, gender, jabatan, pendidikan, nip)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusPegawai(self, nip):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM pegawai WHERE NIP=%s", (nip,))
        self.koneksiDB.commit()
        kursor.close()

    def dataPegawai(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM pegawai ORDER BY NIP ASC")
        return kursor.fetchall()

    def simpanPendaftaran(self, id_pen, no_per, tgl, jenis, pihak, faktor, nip):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO pendaftaran (ID_Pendaftaran, No_Perkaran, Tanggal_Daftar, Jenis_Perkaran, Nama_Pihak, Faktor_Penyebab, NIP) VALUES (%s,%s,%s,%s,%s,%s,%s)"
        val = (id_pen, no_per, tgl, jenis, pihak, faktor, nip)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahPendaftaran(self, id_pen, no_per, tgl, jenis, pihak, faktor, nip):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE pendaftaran SET No_Perkaran=%s, Tanggal_Daftar=%s, Jenis_Perkaran=%s, Nama_Pihak=%s, Faktor_Penyebab=%s, NIP=%s WHERE ID_Pendaftaran=%s"
        val = (no_per, tgl, jenis, pihak, faktor, nip, id_pen)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusPendaftaran(self, id_pen):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM pendaftaran WHERE ID_Pendaftaran=%s", (id_pen,))
        self.koneksiDB.commit()
        kursor.close()

    def dataPendaftaran(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM pendaftaran ORDER BY ID_Pendaftaran ASC")
        return kursor.fetchall()

    def simpanJadwal(self, id_jadwal, id_daftar, tgl, hakim, agenda):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO jadwal_sidang (ID_Jadwal, ID_Pendaftaran, Tanggal_Sidang, Hakim_Majelis, Agenda) VALUES (%s,%s,%s,%s,%s)"
        val = (id_jadwal, id_daftar, tgl, hakim, agenda)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahJadwal(self, id_jadwal, id_daftar, tgl, hakim, agenda):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE jadwal_sidang SET ID_Pendaftaran=%s, Tanggal_Sidang=%s, Hakim_Majelis=%s, Agenda=%s WHERE ID_Jadwal=%s"
        val = (id_daftar, tgl, hakim, agenda, id_jadwal)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusJadwal(self, id_jadwal):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM jadwal_sidang WHERE ID_Jadwal=%s", (id_jadwal,))
        self.koneksiDB.commit()
        kursor.close()

    def dataJadwal(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM jadwal_sidang ORDER BY ID_Jadwal ASC")
        return kursor.fetchall()

    def simpanPutusan(self, id_putusan, id_daftar, tgl, jenis, amar):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO putusan (ID_Putusan, ID_Pendaftaran, Tanggal_Putusan, Jenis_Putusan, Amar_Putusan) VALUES (%s,%s,%s,%s,%s)"
        val = (id_putusan, id_daftar, tgl, jenis, amar)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahPutusan(self, id_putusan, id_daftar, tgl, jenis, amar):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE putusan SET ID_Pendaftaran=%s, Tanggal_Putusan=%s, Jenis_Putusan=%s, Amar_Putusan=%s WHERE ID_Putusan=%s"
        val = (id_daftar, tgl, jenis, amar, id_putusan)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusPutusan(self, id_putusan):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM putusan WHERE ID_Putusan=%s", (id_putusan,))
        self.koneksiDB.commit()
        kursor.close()

    def dataPutusan(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM putusan ORDER BY ID_Putusan ASC")
        return kursor.fetchall()
