import re
import streamlit as st

# Daftar kata dasar untuk angka 1 sampai 11
SATUAN = [
    "",
    "satu",
    "dua",
    "tiga",
    "empat",
    "lima",
    "enam",
    "tujuh",
    "delapan",
    "sembilan",
    "sepuluh",
    "sebelas",
]

# Daftar kata per digit untuk pembacaan angka di belakang koma
DIGIT_DESIMAL = [
    "nol",
    "satu",
    "dua",
    "tiga",
    "empat",
    "lima",
    "enam",
    "tujuh",
    "delapan",
    "sembilan",
]


def terbilang_bulat(n: int) -> str:
    """Mengonversi bilangan bulat positif menjadi teks terbilang Bahasa Indonesia."""
    if n < 12:
        hasil = SATUAN[n]
    elif n < 20:
        hasil = f"{terbilang_bulat(n - 10)} belas"
    elif n < 100:
        hasil = f"{terbilang_bulat(n // 10)} puluh {terbilang_bulat(n % 10)}"
    elif n < 200:
        hasil = f"seratus {terbilang_bulat(n - 100)}"
    elif n < 1000:
        hasil = f"{terbilang_bulat(n // 100)} ratus {terbilang_bulat(n % 100)}"
    elif n < 2000:
        hasil = f"seribu {terbilang_bulat(n - 1000)}"
    elif n < 1_000_000:
        hasil = f"{terbilang_bulat(n // 1000)} ribu {terbilang_bulat(n % 1000)}"
    elif n < 1_000_000_000:
        hasil = f"{terbilang_bulat(n // 1_000_000)} juta {terbilang_bulat(n % 1_000_000)}"
    elif n < 1_000_000_000_000:
        hasil = f"{terbilang_bulat(n // 1_000_000_000)} miliar {terbilang_bulat(n % 1_000_000_000)}"
    elif n < 1_000_000_000_000_000:
        hasil = f"{terbilang_bulat(n // 1_000_000_000_000)} triliun {terbilang_bulat(n % 1_000_000_000_000)}"
    elif n < 1_000_000_000_000_000_000:
        hasil = f"{terbilang_bulat(n // 1_000_000_000_000_000)} kuadriliun {terbilang_bulat(n % 1_000_000_000_000_000)}"
    else:
        raise ValueError("Angka melebihi batas maksimal (999 kuadriliun).")

    # Menghapus spasi berlebih jika sisa bagi bernilai 0
    return " ".join(hasil.split())


def konversi_terbilang(teks_input: str, mode_rupiah: bool = False) -> str:
    """Memvalidasi input string dan mengonversinya ke format terbilang lengkap."""
    bersih = teks_input.strip().replace(" ", "")
    if not bersih:
        raise ValueError("Input tidak boleh kosong.")

    # Cek tanda negatif di awal
    is_negatif = False
    if bersih.startswith("-"):
        is_negatif = True
        bersih = bersih[1:]
    elif bersih.startswith("+"):
        bersih = bersih[1:]

    # Normalisasi tanda koma menjadi titik sebagai pemisah desimal
    bersih = bersih.replace(",", ".")

    # Validasi agar hanya berisi digit angka dan maksimal satu titik desimal
    if not re.fullmatch(r"\d+(\.\d+)?", bersih):
        raise ValueError(
            "Format tidak valid. Masukkan angka saja tanpa pemisah ribuan (gunakan titik atau koma untuk desimal)."
        )

    # Pisahkan bagian bulat dan bagian desimal
    if "." in bersih:
        bagian_bulat, bagian_desimal = bersih.split(".", maxsplit=1)
    else:
        bagian_bulat, bagian_desimal = bersih, ""

    angka_bulat = int(bagian_bulat)

    # Konversi bagian bulat
    kata_bulat = "nol" if angka_bulat == 0 else terbilang_bulat(angka_bulat)

    # Konversi bagian desimal jika ada
    if bagian_desimal:
        kata_desimal = " ".join(DIGIT_DESIMAL[int(digit)] for digit in bagian_desimal)
        hasil = f"{kata_bulat} koma {kata_desimal}"
    else:
        hasil = kata_bulat

    # Tambahkan awalan 'minus' jika bernilai negatif dan bukan nol
    nilai_nol = angka_bulat == 0 and (not bagian_desimal or int(bagian_desimal) == 0)
    if is_negatif and not nilai_nol:
        hasil = f"minus {hasil}"

    # Tambahkan satuan 'rupiah' jika mode mata uang dipilih
    if mode_rupiah:
        hasil = f"{hasil} rupiah"

    return hasil.capitalize()


# --- Antarmuka Web Streamlit ---
st.set_page_config(
    page_title="Konversi Angka ke Terbilang",
    page_icon="🔢",
    layout="centered",
)

st.title("🔢 Konversi Angka ke Terbilang")
st.write(
    "Aplikasi pengubah bilangan bulat, negatif, dan desimal menjadi teks terbilang dalam Bahasa Indonesia."
)

# Input angka dari pengguna
input_angka = st.text_input(
    "Masukkan Angka:",
    placeholder="Contoh: 1542500 atau -125.5",
    help="Ketik angka tanpa titik pemisah ribuan. Gunakan titik (.) atau koma (,) untuk angka desimal.",
)

# Pilihan mode output
mode = st.radio(
    "Pilih Format Output:",
    options=["Angka Biasa", "Mata Uang (Rupiah)"],
    horizontal=True,
)

# Proses konversi saat input diisi
if input_angka:
    try:
        is_rupiah = mode == "Mata Uang (Rupiah)"
        hasil_teks = konversi_terbilang(input_angka, mode_rupiah=is_rupiah)

        st.subheader("Hasil Terbilang:")
        st.success(hasil_teks)
    except ValueError as err:
        st.error(f"Kesalahan Input: {err}")

# Panduan singkat pengujian
with st.expander("Lihat Contoh Uji Coba"):
    st.markdown(
        """
        * **Angka Nol:** `0` → *Nol*
        * **Belasan & Ratusan:** `11` → *Sebelas* | `100` → *Seratus*
        * **Ribuan:** `1000` → *Seribu* | `1150` → *Seribu seratus lima puluh*
        * **Jutaan:** `2500000` → *Dua juta lima ratus ribu*
        * **Negatif:** `-450` → *Minus empat ratus lima puluh*
        * **Desimal:** `12.05` → *Dua belas koma nol lima*
        """
    )
