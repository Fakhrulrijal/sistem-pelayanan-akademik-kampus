# Sistem Pelayanan Akademik Kampus (UNISDA)

Aplikasi web **Sistem Pelayanan Akademik Kampus** berbasis **Python (Flask)** yang dirancang untuk memenuhi tugas ujian **Pemrograman Berorientasi Objek (PBO)**. Aplikasi ini menyediakan layanan akademik mahasiswa secara online, meliputi pengisian Kartu Rencana Studi (KRS), pengajuan Surat Keterangan Aktif, dan pengajuan Konsultasi Akademik dengan dosen.

---

## Fitur Utama

1. **Login & Session Mahasiswa (`/`)**
   - Mahasiswa masuk menggunakan **Nama**, **NIM**, dan **Jurusan / Prodi** yang disimpan pada Flask `session`.
2. **Menu Layanan Akademik (`/layanan`)**
   - Halaman dashboard untuk memilih layanan akademik yang tersedia serta tombol **Logout** (`/logout`).
3. **Pengisian KRS (`/krs`)**
   - Menampilkan daftar mata kuliah yang tersedia (`INF101`–`INF104`) beserta jumlah SKS.
   - Validasi total SKS agar tidak melebihi batas maksimal **24 SKS**.
   - Menampilkan ringkasan hasil pengajuan KRS (`hasil_krs.html`).
4. **Surat Keterangan Aktif (`/surat-aktif`)**
   - Formulir pengajuan surat keterangan mahasiswa aktif berdasarkan **Semester** dan **Keperluan**.
   - Menghasilkan nomor surat otomatis (format `SKA/<nomor>/UNIV/2026`).
5. **Konsultasi Akademik (`/konsultasi` & `/konsultasi/hasil`)**
   - Formulir pengajuan konsultasi mahasiswa dengan dosen pembimbing (Prodi, Semester, Dosen, Jadwal, dan Deskripsi) beserta halaman ringkasan hasilnya.

---

## Konsep PBO (OOP) yang Diterapkan

Proyek ini mengimplementasikan empat pilar utama Pemrograman Berorientasi Objek di dalam folder `models/`:

- **Abstraction**
  - Class abstrak `LayananAkademik(ABC)` pada `models/layanan.py` mendefinisikan `@abstractmethod proses_layanan(self, pengguna)` sebagai kontrak bagi seluruh layanan akademik.
- **Inheritance (Pewarisan)**
  - `Mahasiswa` dan `Dosen` mewarisi class dasar `Pengguna` (`models/pengguna.py`).
  - `LayananKRS`, `LayananSuratAktif`, dan `LayananKonsultasi` mewarisi class abstrak `LayananAkademik` (`models/layanan.py`).
- **Encapsulation (Enkapsulasi)**
  - Penggunaan atribut *private* (`__nama`, `__id_pengguna`, `__sks_diambil`, `__mata_kuliah_tersedia`, `__nomor_surat`, `__dosen_tersedia`) dan *protected* (`_jurusan`, `_nama_layanan`) yang diakses melalui method *getter* dan *setter* (seperti `get_nama()`, `set_nama()`, `get_sks()`, `set_sks()`).
- **Polymorphism (Polimorfisme)**
  - Method `info_pengguna()` di-*override* pada `Mahasiswa` dan `Dosen` untuk menampilkan informasi spesifik masing-masing peran.
  - Method `proses_layanan()` diimplementasikan dengan logika yang berbeda pada `LayananKRS`, `LayananSuratAktif`, dan `LayananKonsultasi`.

---

## Struktur Proyek

```text
sistem-pelayanan-akademik-kampus/
├── app.py                          # Entry point & routing utama Flask
├── controllers/
│   ├── __init__.py
│   └── layana_controler.py         # Blueprint controller layanan akademik
├── models/
│   ├── __init__.py
│   ├── pengguna.py                 # Class Pengguna, Mahasiswa, Dosen
│   └── layanan.py                  # Class LayananAkademik, LayananKRS, LayananSuratAktif, LayananKonsultasi
├── static/
│   ├── Picture1.jpg                # Aset gambar
│   └── style.css                   # Stylesheet tampilan web
├── templates/
│   ├── index.html                  # Halaman login mahasiswa
│   ├── layanan.html                # Halaman menu utama layanan
│   ├── krs.html                    # Halaman pengisian KRS
│   ├── hasil_krs.html              # Halaman hasil pengajuan KRS
│   ├── surat_aktif.html            # Halaman pengajuan & hasil surat aktif
│   ├── from_konsultasi.html        # Halaman formulir konsultasi akademik
│   └── hasil_konsultasi.html       # Halaman ringkasan hasil konsultasi
├── .gitignore
└── README.md
```

---

## Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python 3
- **Framework Web:** Flask
- **Frontend:** HTML5, CSS3 (Jinja2 Templates)

---

## Cara Menjalankan Proyek

1. **Clone repository ini**
   ```bash
   git clone https://github.com/Fakhrulrijal/sistem-pelayanan-akademik-kampus.git
   cd sistem-pelayanan-akademik-kampus
   ```

2. **Install Flask** (disarankan menggunakan virtual environment)
   ```bash
   pip install flask
   ```

3. **Jalankan aplikasi**
   ```bash
   python app.py
   ```

4. **Buka di browser**
   Akses `http://127.0.0.1:5000` melalui browser Anda.
