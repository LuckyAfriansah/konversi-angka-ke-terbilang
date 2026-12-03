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

    return " ".join(hasil.split())


def konversi_terbilang(teks_input: str, mode_rupiah: bool = False) -> str:
    """Memvalidasi format angka Indonesia (titik = ribuan, koma = desimal) dan mengonversinya."""
    bersih = teks_input.strip().replace(" ", "")
    if not bersih:
        raise ValueError("Input tidak boleh kosong.")

    # Cek tanda negatif atau positif di awal
    is_negatif = False
    if bersih.startswith("-"):
        is_negatif = True
        bersih = bersih[1:]
    elif bersih.startswith("+"):
        bersih = bersih[1:]

    # Pisahkan bagian bulat dan desimal menggunakan koma (,)
    if bersih.count(",") > 1:
        raise ValueError("Tanda koma (,) desimal hanya boleh digunakan satu kali.")

    if "," in bersih:
        bagian_bulat_str, bagian_desimal = bersih.split(",", maxsplit=1)
        if not bagian_desimal.isdigit():
            raise ValueError("Angka di belakang koma (,) tidak valid.")
    else:
        bagian_bulat_str, bagian_desimal = bersih, ""

    # Validasi bagian bulat: boleh tanpa titik (100000) atau bertitik per 3 digit (100.000)
    pola_tanpa_titik = re.fullmatch(r"\d+", bagian_bulat_str)
    pola_dengan_titik = re.fullmatch(r"\d{1,3}(\.\d{3})+", bagian_bulat_str)

    if not (pola_tanpa_titik or pola_dengan_titik):
        raise ValueError(
            "Format angka tidak valid. Gunakan titik (.) per 3 digit untuk ribuan (contoh: 100.000) dan koma (,) untuk desimal (contoh: 12,5)."
        )

    # Hapus titik pemisah ribuan sebelum diubah ke integer
    angka_bulat = int(bagian_bulat_str.replace(".", ""))

    # Konversi bagian bulat
    kata_bulat = "nol" if angka_bulat == 0 else terbilang_bulat(angka_bulat)

    # Konversi bagian desimal jika ada
    if bagian_desimal:
        kata_desimal = " ".join(DIGIT_DESIMAL[int(digit)] for digit in bagian_desimal)
        hasil = f"{kata_bulat} koma {kata_desimal}"
    else:
        hasil = kata_bulat

    # Tambahkan awalan 'minus' jika negatif dan bernilai bukan nol
    nilai_nol = angka_bulat == 0 and (not bagian_desimal or int(bagian_desimal) == 0)
    if is_negatif and not nilai_nol:
        hasil = f"minus {hasil}"

    # Tambahkan akhiran 'rupiah' jika mode mata uang dipilih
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

input_angka = st.text_input(
    "Masukkan Angka:",
    placeholder="Contoh: 100.000 atau 1.500.000,75",
    help="Gunakan titik (.) sebagai pemisah ribuan per 3 digit dan koma (,) untuk angka desimal.",
)

mode = st.radio(
    "Pilih Format Output:",
    options=["Angka Biasa", "Mata Uang (Rupiah)"],
    horizontal=True,
)

if input_angka:
    try:
        is_rupiah = mode == "Mata Uang (Rupiah)"
        hasil_teks = konversi_terbilang(input_angka, mode_rupiah=is_rupiah)

        st.subheader("Hasil Terbilang:")
        st.success(hasil_teks)
    except ValueError as err:
        st.error(f"Kesalahan Input: {err}")

with st.expander("Lihat Contoh Uji Coba"):
    st.markdown(
        """
        * **Ribuan dengan titik:** `100.000` → *Seratus ribu*
        * **Jutaan dengan titik:** `2.500.000` → *Dua juta lima ratus ribu*
        * **Tanpa titik:** `100000` → *Seratus ribu*
        * **Negatif:** `-450.000` → *Minus empat ratus lima puluh ribu*
        * **Desimal dengan koma:** `12,05` → *Dua belas koma nol lima*
        """
    )
