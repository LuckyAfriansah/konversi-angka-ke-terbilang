import base64
import html
import os
import re
import streamlit as st

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Konversi Angka ke Terbilang",
    page_icon="🔢",
    layout="centered",
)


def muat_gambar_latar() -> str | None:
    """Mencari file gambar (termasuk .jfif) di folder aplikasi dan mengubahnya ke Base64."""
    direktori = os.path.dirname(os.path.abspath(__file__))
    ekstensi_didukung = (".jpg", ".jpeg", ".png", ".webp", ".jfif")
    prioritas_nama = (
        "background.jpg",
        "background.jpeg",
        "background.png",
        "background.jfif",
        "bg.jpg",
        "bg.png",
    )

    semua_file = os.listdir(direktori)
    path_terpilih = None

    # 1. Cek nama file prioritas (tidak peka huruf besar/kecil)
    for target in prioritas_nama:
        for nama_file in semua_file:
            if nama_file.lower() == target:
                path_terpilih = os.path.join(direktori, nama_file)
                break
        if path_terpilih:
            break

    # 2. Jika tidak memakai nama default, ambil file gambar pertama di folder utama
    if not path_terpilih:
        kandidat_gambar = sorted(
            f for f in semua_file if f.lower().endswith(ekstensi_didukung)
        )
        if kandidat_gambar:
            path_terpilih = os.path.join(direktori, kandidat_gambar[0])

    if not path_terpilih or not os.path.isfile(path_terpilih):
        return None

    ext_file = os.path.splitext(path_terpilih)[1].lower()
    if ext_file == ".png":
        mime = "image/png"
    elif ext_file == ".webp":
        mime = "image/webp"
    else:
        # .jpg, .jpeg, dan .jfif menggunakan MIME image/jpeg
        mime = "image/jpeg"

    with open(path_terpilih, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"


data_uri_bg = muat_gambar_latar()

if data_uri_bg:
    css_background = f"""
    [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    .stApp {{
        background-image: linear-gradient(rgba(15, 23, 42, 0.18), rgba(15, 23, 42, 0.35)),
                          url("{data_uri_bg}") !important;
        background-size: cover !important;
        background-position: center 20% !important;
        background-repeat: no-repeat !important;
        background-attachment: fixed !important;
    }}
    """
else:
    css_background = """
    [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%) !important;
    }
    """

# --- Custom CSS (Background + Glassmorphism Transparan) ---
st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {{
    font-family: 'Plus Jakarta Sans', sans-serif;
}}

{css_background}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

/* Panel kaca transparan agar gambar latar tetap terlihat jelas */
[data-testid="stMainBlockContainer"] {{
    background: rgba(15, 23, 42, 0.65);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 22px;
    padding: 2rem 2.2rem;
    margin-top: 1.5rem;
    margin-bottom: 2rem;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
}}

[data-testid="stMainBlockContainer"] label,
[data-testid="stMainBlockContainer"] [data-testid="stWidgetLabel"] p,
[data-testid="stMainBlockContainer"] .stCaption,
[data-testid="stMainBlockContainer"] p,
[data-testid="stMainBlockContainer"] li {{
    color: #f8fafc !important;
}}

.hero-card {{
    background: linear-gradient(135deg, rgba(15, 118, 110, 0.85) 0%, rgba(2, 132, 199, 0.85) 100%);
    padding: 1.5rem 1.8rem;
    border-radius: 16px;
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.25);
    box-shadow: 0 10px 25px rgba(2, 132, 199, 0.25);
    margin-bottom: 1.4rem;
}}

.hero-badge {{
    display: inline-block;
    background: rgba(255, 255, 255, 0.22);
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.55rem;
    color: #ffffff !important;
}}

.hero-title {{
    font-size: 1.75rem;
    font-weight: 800;
    margin: 0;
    line-height: 1.25;
    color: #ffffff !important;
}}

.hero-subtitle {{
    font-size: 0.92rem;
    margin-top: 0.4rem;
    margin-bottom: 0;
    color: rgba(255, 255, 255, 0.95) !important;
}}

.result-card {{
    background: rgba(16, 185, 129, 0.20);
    border: 1px solid rgba(52, 211, 153, 0.50);
    border-left: 6px solid #10b981;
    border-radius: 14px;
    padding: 1.3rem 1.45rem;
    margin-top: 0.8rem;
    margin-bottom: 1rem;
}}

.result-label {{
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #34d399 !important;
    margin-bottom: 0.3rem;
}}

.result-number-preview {{
    font-size: 0.9rem;
    color: #e2e8f0 !important;
    margin-bottom: 0.45rem;
    font-family: monospace;
}}

.result-text {{
    font-size: 1.22rem;
    font-weight: 700;
    line-height: 1.5;
    margin: 0;
    color: #ffffff !important;
}}

.stButton > button {{
    border-radius: 10px;
    font-weight: 600;
    background-color: rgba(30, 41, 59, 0.80) !important;
    color: #f8fafc !important;
    border: 1px solid rgba(255, 255, 255, 0.25) !important;
    transition: all 0.2s ease;
}}

.stButton > button:hover {{
    border-color: #38bdf8 !important;
    background-color: rgba(2, 132, 199, 0.55) !important;
}}

.footer-note {{
    text-align: center;
    font-size: 0.8rem;
    color: rgba(248, 250, 252, 0.78) !important;
    margin-top: 2rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(255, 255, 255, 0.18);
}}
</style>
""",
    unsafe_allow_html=True,
)

# --- Konstanta Kata Terbilang ---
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


# --- Logika Konversi ---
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


def konversi_terbilang(
    teks_input: str, mode_rupiah: bool = False, gaya_huruf: str = "Kalimat"
) -> tuple[str, str]:
    """Mengembalikan tuple (angka_terformat, teks_terbilang)."""
    bersih = teks_input.strip().replace(" ", "")
    if not bersih:
        raise ValueError("Input tidak boleh kosong.")

    is_negatif = False
    if bersih.startswith("-"):
        is_negatif = True
        bersih = bersih[1:]
    elif bersih.startswith("+"):
        bersih = bersih[1:]

    if bersih.count(",") > 1:
        raise ValueError("Tanda koma (,) desimal hanya boleh digunakan satu kali.")

    if "," in bersih:
        bagian_bulat_str, bagian_desimal = bersih.split(",", maxsplit=1)
        if not bagian_desimal.isdigit():
            raise ValueError("Angka di belakang koma (,) tidak valid.")
    else:
        bagian_bulat_str, bagian_desimal = bersih, ""

    pola_tanpa_titik = re.fullmatch(r"\d+", bagian_bulat_str)
    pola_dengan_titik = re.fullmatch(r"\d{1,3}(\.\d{3})+", bagian_bulat_str)

    if not (pola_tanpa_titik or pola_dengan_titik):
        raise ValueError(
            "Format angka tidak valid. Gunakan titik (.) per 3 digit untuk ribuan (contoh: 100.000) dan koma (,) untuk desimal (contoh: 12,5)."
        )

    angka_bulat = int(bagian_bulat_str.replace(".", ""))
    kata_bulat = "nol" if angka_bulat == 0 else terbilang_bulat(angka_bulat)

    if bagian_desimal:
        kata_desimal = " ".join(DIGIT_DESIMAL[int(digit)] for digit in bagian_desimal)
        hasil = f"{kata_bulat} koma {kata_desimal}"
    else:
        hasil = kata_bulat

    nilai_nol = angka_bulat == 0 and (not bagian_desimal or int(bagian_desimal) == 0)
    if is_negatif and not nilai_nol:
        hasil = f"minus {hasil}"

    if mode_rupiah:
        hasil = f"{hasil} rupiah"

    bulat_rapi = f"{angka_bulat:,}".replace(",", ".")
    tanda = "-" if (is_negatif and not nilai_nol) else ""
    desimal_rapi = f",{bagian_desimal}" if bagian_desimal else ""
    awalan_rp = "Rp " if mode_rupiah else ""
    angka_terformat = f"{awalan_rp}{tanda}{bulat_rapi}{desimal_rapi}"

    if gaya_huruf == "KAPITAL SEMUA":
        hasil_akhir = hasil.upper()
    elif gaya_huruf == "Judul (Title Case)":
        hasil_akhir = hasil.title()
    else:
        hasil_akhir = hasil.capitalize()

    return angka_terformat, hasil_akhir


# --- State Management ---
if "angka_input" not in st.session_state:
    st.session_state.angka_input = ""
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []


def isi_contoh(nilai: str) -> None:
    st.session_state.angka_input = nilai


def reset_input() -> None:
    st.session_state.angka_input = ""


# --- Header Hero Banner ---
st.markdown(
    """
<div class="hero-card">
    <div class="hero-badge">Tugas Pengantar Teknologi Informasi</div>
    <h1 class="hero-title">🔢 Konversi Angka ke Terbilang</h1>
    <p class="hero-subtitle">Ubah nominal bilangan bulat, negatif, dan desimal menjadi teks terbilang Bahasa Indonesia secara instan.</p>
</div>
""",
    unsafe_allow_html=True,
)

# --- Bagian Input Utama ---
col_input, col_clear = st.columns([5, 1], vertical_alignment="bottom")
with col_input:
    st.text_input(
        "Masukkan Nominal Angka",
        key="angka_input",
        placeholder="Ketik angka, misal: 100.000 atau 1.250.000,50",
        help="Gunakan titik (.) sebagai pemisah ribuan dan koma (,) untuk desimal.",
    )
with col_clear:
    st.button("Reset", on_click=reset_input, use_container_width=True)

# --- Tombol Uji Cepat 1-Klik ---
st.caption("⚡ Coba cepat dengan contoh angka:")
c1, c2, c3, c4 = st.columns(4)
c1.button("100.000", on_click=isi_contoh, args=("100.000",), use_container_width=True)
c2.button(
    "1.500.000", on_click=isi_contoh,
