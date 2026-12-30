from abc import ABC, abstractmethod


class LayananAkademik(ABC):
    
    def __init__(self, nama_layanan):
        self._nama_layanan = nama_layanan  
    
    @property
    def get_nama_layanan(self):
        return self._nama_layanan
    
    @abstractmethod
    def proses_layanan(self, pengguna):
        pass
    
    def info_layanan(self):
        return f"Layanan: {self._nama_layanan}"


class LayananKRS(LayananAkademik):
    def __init__(self):
        super().__init__("Pengisian KRS")
        self.__mata_kuliah_tersedia = [
            {"kode": "INF101", "nama": "Algoritma Pemrograman", "sks": 3},
            {"kode": "INF102", "nama": "Basis Data", "sks": 3},
            {"kode": "INF103", "nama": "Pemrograman Web", "sks": 4},
            {"kode": "INF104", "nama": "Jaringan Komputer", "sks": 3}
        ]
    
    def get_mata_kuliah(self):
        return self.__mata_kuliah_tersedia
    
    #  implementasi method abstract
    def proses_layanan(self, mahasiswa, mata_kuliah_dipilih):
        if not isinstance(mahasiswa, object):
            return {"status": "error", "pesan": "Data mahasiswa tidak valid"}
        
        total_sks = sum(mk["sks"] for mk in mata_kuliah_dipilih)
        
        if total_sks > 24:
            return {
                "status": "gagal",
                "pesan": "Total SKS melebihi batas maksimal (24 SKS)",
                "total_sks": total_sks
            }
        
        mahasiswa.set_sks(total_sks)
        
        return {
            "status": "berhasil",
            "pesan": f"KRS berhasil diajukan untuk {mahasiswa.get_nama()}",
            "mata_kuliah": mata_kuliah_dipilih,
            "total_sks": total_sks,
            "mahasiswa": mahasiswa.info_pengguna()
        }


class LayananSuratAktif(LayananAkademik):
    """Subclass untuk layanan Surat Keterangan Aktif"""
    
    def __init__(self):
        super().__init__("Surat Keterangan Aktif")
        self.__nomor_surat = 1000
    
    # Polymorphism: implementasi method abstract dengan cara berbeda
    def proses_layanan(self, mahasiswa, semester, keperluan):
        if not isinstance(mahasiswa, object):
            return {"status": "error", "pesan": "Data mahasiswa tidak valid"}
        
        self.__nomor_surat += 1
        nomor = f"SKA/{self.__nomor_surat}/UNIV/2026"
        
        return {
            "status": "berhasil",
            "pesan": "Surat Keterangan Aktif berhasil dibuat",
            "nomor_surat": nomor,
            "mahasiswa": mahasiswa.info_pengguna(),
            "semester": semester,
            "keperluan": keperluan,
            "tanggal_terbit": "03 Januari 2026"
        }


class LayananKonsultasi(LayananAkademik):
    """Subclass untuk layanan Konsultasi Akademik"""
    
    def __init__(self):
        super().__init__("Konsultasi Akademik")
        self.__dosen_tersedia = [
            {"nama": "Dr. Ahmad Suryadi, M.Kom", "keahlian": "Algoritma & Pemrograman"},
            {"nama": "Prof. Siti Nurhaliza, Ph.D", "keahlian": "Basis Data & Big Data"},
            {"nama": "Ir. Budi Santoso, M.T", "keahlian": "Jaringan & Keamanan Siber"}
        ]
    
    def get_dosen(self):
        return self.__dosen_tersedia
    
    # Polymorphism: implementasi method abstract dengan logika berbeda
    def proses_layanan(self, mahasiswa, topik, dosen_pilihan, jadwal):
        if not isinstance(mahasiswa, object):
            return {"status": "error", "pesan": "Data mahasiswa tidak valid"}
        
        return {
            "status": "berhasil",
            "pesan": "Jadwal konsultasi berhasil dibuat",
            "mahasiswa": mahasiswa.info_pengguna(),
            "topik": topik,
            "dosen": dosen_pilihan,
            "jadwal": jadwal,
            "ruangan": "Ruang Konsultasi Lantai 3"
        }

