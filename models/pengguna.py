class Pengguna:
    
    def __init__(self, nama, id_pengguna):
        self.__nama = nama  
        self.__id_pengguna = id_pengguna
    
    def get_nama(self):
        return self.__nama
    
    def set_nama(self, nama):
        self.__nama = nama
    
    def get_id(self):
        return self.__id_pengguna
    
    def set_id(self, id_pengguna):
        self.__id_pengguna = id_pengguna
    
    def info_pengguna(self):
        return f"Nama: {self.__nama}, ID: {self.__id_pengguna}"


class Mahasiswa(Pengguna):

    def __init__(self, nama, nim, jurusan):
        super().__init__(nama, nim)
        self._jurusan = jurusan
        self.__sks_diambil = 0
    
    def get_jurusan(self):
        return self._jurusan
    
    def set_jurusan(self, jurusan):
        self._jurusan = jurusan
    
    def get_sks(self):
        return self.__sks_diambil
    
    def set_sks(self, sks):
        self.__sks_diambil = sks
    
    def info_pengguna(self):
        return f"Mahasiswa - {super().info_pengguna()}, Jurusan: {self._jurusan}"


class Dosen(Pengguna):
    """Class Dosen - turunan dari Pengguna"""
    
    def __init__(self, nama, nip, mata_kuliah):
        super().__init__(nama, nip)
        self.__mata_kuliah = mata_kuliah
    
    def get_mata_kuliah(self):
        return self.__mata_kuliah
    
    def set_mata_kuliah(self, mata_kuliah):
        self.__mata_kuliah = mata_kuliah
    
    def info_pengguna(self):
        return f"Dosen - {super().info_pengguna()}, Mata Kuliah: {self.__mata_kuliah}"

