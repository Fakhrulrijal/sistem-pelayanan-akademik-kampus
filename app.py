from flask import Flask, request, redirect, url_for, session, render_template
from models.pengguna import Mahasiswa
from models.layanan import (
    LayananKRS,
    LayananSuratAktif
)
from datetime import date

app = Flask(__name__)
app.secret_key = "secret-key-akademik"


# =========================
# LOGIN MAHASISWA
# =========================
@app.route("/", methods=["GET", "POST"])
def login_pengguna():
    if request.method == "POST":
        session["nama"] = request.form["nama"]
        session["nim"] = request.form["nim"]
        session["jurusan"] = request.form["jurusan"]
        return redirect(url_for("menu_layanan"))

    return render_template("index.html")


# =========================
# MENU LAYANAN
# =========================
@app.route("/layanan")
def menu_layanan():
    if "nama" not in session:
        return redirect(url_for("login_pengguna"))

    return render_template("layanan.html")


# =========================
# KRS
# =========================
@app.route("/krs", methods=["GET", "POST"])
def krs():
    if "nama" not in session:
        return redirect(url_for("login_pengguna"))

    mahasiswa = Mahasiswa(
        session["nama"],
        session["nim"],
        session["jurusan"]
    )

    layanan = LayananKRS()
    daftar_mk = layanan.get_mata_kuliah()

    if request.method == "POST":
        kode_dipilih = request.form.getlist("mata_kuliah")
        mata_kuliah_dipilih = [
            mk for mk in daftar_mk if mk["kode"] in kode_dipilih
        ]

        hasil = layanan.proses_layanan(mahasiswa, mata_kuliah_dipilih)
        return render_template("hasil_krs.html", hasil=hasil)

    return render_template("krs.html", mata_kuliah=daftar_mk)


@app.route("/surat-aktif", methods=["GET", "POST"])
def surat_aktif():
    if "nama" not in session:
        return redirect(url_for("login_pengguna"))

    data = None

    if request.method == "POST":
        semester = request.form.get("semester")
        keperluan = request.form.get("keperluan")

        mahasiswa = Mahasiswa(
            session["nama"],      # AMBIL DARI SESSION ✅
            session["nim"],
            session["jurusan"]
        )

        layanan = LayananSuratAktif()
        data = layanan.proses_layanan(
            mahasiswa,
            semester=semester,
            keperluan=keperluan
        )

    return render_template("surat_aktif.html", data=data)



# =========================
# KONSULTASI - FORM
# =========================
@app.route("/konsultasi", methods=["GET", "POST"])
def konsultasi():
    if "nama" not in session:
        return redirect(url_for("login_pengguna"))

    if request.method == "POST":
        session["nama_konsultasi"] = request.form["nama"]
        session["prodi"] = request.form["prodi"]
        session["semester"] = request.form["semester"]
        session["dosen"] = request.form["dosen"]
        session["jadwal"] = request.form["jadwal"]
        session["deskripsi"] = request.form["deskripsi"]

        return redirect(url_for("hasil_konsultasi"))

    return render_template("from_konsultasi.html")


# =========================
# KONSULTASI - HASIL
# =========================
@app.route("/konsultasi/hasil")
def hasil_konsultasi():
    if "nama_konsultasi" not in session:
        return redirect(url_for("konsultasi"))

    return render_template(
        "hasil_konsultasi.html",
        nama=session["nama_konsultasi"],
        prodi=session["prodi"],
        semester=session["semester"],
        dosen=session["dosen"],
        jadwal=session["jadwal"],
        deskripsi=session["deskripsi"]
    )


# =========================
# LOGOUT
# =========================
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login_pengguna"))


if __name__ == "__main__":
    app.run(debug=True)
