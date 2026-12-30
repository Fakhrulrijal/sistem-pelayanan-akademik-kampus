from flask import Blueprint, render_template, request
from models import Mahasiswa, LayananKRS, LayananSuratAktif, LayananKonsultasi

layanan_bp = Blueprint('layanan', __name__)

# Simulasi data mahasiswa
mahasiswa_dummy = Mahasiswa("Andi Wijaya", "2024001", "Teknik Informatika")


@layanan_bp.route('/')
def index():
    """Halaman utama - menampilkan pilihan layanan"""
    layanan_list = [
        {
            "id": "krs",
            "nama": "Pengisian KRS",
            "deskripsi": "Layanan pengisian Kartu Rencana Studi untuk semester baru",
            "icon": "📚"
        },
        {
            "id": "surat_aktif",
            "nama": "Surat Keterangan Aktif",
            "deskripsi": "Pembuatan surat keterangan mahasiswa aktif",
            "icon": "📄"
        },
        {
            "id": "konsultasi",
            "nama": "Konsultasi Akademik",
            "deskripsi": "Jadwal konsultasi dengan dosen pembimbing akademik",
            "icon": "💬"
        }
    ]
    return render_template('index.html', layanan=layanan_list, mahasiswa=mahasiswa_dummy)


@layanan_bp.route('/layanan/krs', methods=['GET', 'POST'])
def krs():
    """Handler untuk Layanan KRS"""
    layanan_krs = LayananKRS()
    
    if request.method == 'POST':
        mata_kuliah_dipilih = []
        for mk in layanan_krs.get_mata_kuliah():
            if request.form.get(f"mk_{mk['kode']}"):
                mata_kuliah_dipilih.append(mk)
        
        hasil = layanan_krs.proses_layanan(mahasiswa_dummy, mata_kuliah_dipilih)
        return render_template('hasil.html', hasil=hasil, layanan="KRS", mahasiswa=mahasiswa_dummy)
    
    return render_template('krs.html', 
                         mata_kuliah=layanan_krs.get_mata_kuliah(),
                         mahasiswa=mahasiswa_dummy)


@layanan_bp.route('/layanan/surat-aktif', methods=['GET', 'POST'])
def surat_aktif():
    """Handler untuk Layanan Surat Aktif"""
    layanan_surat = LayananSuratAktif()
    
    if request.method == 'POST':
        semester = request.form.get('semester')
        keperluan = request.form.get('keperluan')
        hasil = layanan_surat.proses_layanan(mahasiswa_dummy, semester, keperluan)
        return render_template('hasil.html', hasil=hasil, layanan="Surat Aktif", mahasiswa=mahasiswa_dummy)
    
    return render_template('surat_aktif.html', mahasiswa=mahasiswa_dummy)


@layanan_bp.route('/layanan/konsultasi', methods=['GET', 'POST'])
def konsultasi():
    """Handler untuk Layanan Konsultasi"""
    layanan_konsul = LayananKonsultasi()
    
    if request.method == 'POST':
        topik = request.form.get('topik')
        dosen = request.form.get('dosen')
        jadwal = request.form.get('jadwal')
        hasil = layanan_konsul.proses_layanan(mahasiswa_dummy, topik, dosen, jadwal)
        return render_template('hasil.html', hasil=hasil, layanan="Konsultasi", mahasiswa=mahasiswa_dummy)
    
    return render_template('konsultasi.html', 
                         dosen_list=layanan_konsul.get_dosen(),
                         mahasiswa=mahasiswa_dummy)

