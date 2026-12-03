import html
import re
import streamlit as st

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Konversi Angka ke Terbilang",
    page_icon="🔢",
    layout="centered",
)

# --- Custom CSS untuk Tampilan Modern (Adaptif Dark & Light Mode) ---
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.hero-card {
    background: linear-gradient(135deg, #0f766e 0%, #0284c7 100%);
    padding: 1.8rem 2rem;
    border-radius: 18px;
    color: #ffffff;
    box-shadow: 0 10px 25px rgba(2, 132, 199, 0.22);
    margin-bottom: 1.5rem;
}

.hero-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.18);
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}

.hero-title {
    font-size: 1.85rem;
    font-weight: 800;
    margin: 0;
    line-height: 1.25;
    color: #ffffff;
}

.hero-subtitle {
    font-size: 0.95rem;
    margin-top: 0.45rem;
    margin-bottom: 0;
    color: rgba(255, 255, 255, 0.9);
}

.result-card {
    background: rgba(16, 185, 129, 0.10);
    border: 1px solid rgba(16, 185, 129, 0.35);
    border-left: 6px solid #10b981;
    border-radius: 14px;
    padding: 1.35rem 1.5rem;
    margin-top: 0.8rem;
    margin-bottom: 1rem;
}

.result-label {
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #10b981;
    margin-bottom: 0.35rem;
}

.result-number-preview {
    font-size: 0.9rem;
    opacity: 0.8;
    margin-bottom: 0.5rem;
    font-family: monospace;
}

.result-text {
    font-size: 1.25rem;
    font-weight: 700;
    line-height: 1.5;
    margin: 0;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.footer-note {
    text-align: center;
    font-size: 0.8rem;
    opacity: 0.65;
    margin-top: 2.5rem;
    padding-top: 1rem;
    border-top: 1px solid rgba(128, 128, 128, 0.2);
}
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

    # Format tampilan angka rapi dengan pemisah ribuan titik
    bulat_rapi = f"{angka_bulat:,}".replace(",", ".")
    tanda = "-" if (is_negatif and not nilai_nol) else ""
    desimal_rapi = f",{bagian_desimal}" if bagian_desimal else ""
    awalan_rp = "Rp " if mode_rupiah else ""
    angka_terformat = f"{awalan_rp}{tanda}{bulat_rapi}{desimal_rapi}"

    # Terapkan gaya kapitalisasi huruf
    if gaya_huruf == "KAPITAL SEMUA":
        hasil_akhir = hasil.upper()
    elif gaya_huruf == "Judul (Title Case)":
        hasil_akhir = hasil.title()
    else:
        hasil_akhir = hasil.capitalize()

    return angka_terformat, hasil_akhir


# --- State Management untuk Tombol Contoh & Riwayat ---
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
    "1.500.000", on_click=isi_contoh, args=("1.500.000",), use_container_width=True
)
c3.button("25,75", on_click=isi_contoh, args=("25,75",), use_container_width=True)
c4.button("-450.000", on_click=isi_contoh, args=("-450.000",), use_container_width=True)

st.write("")

# --- Pengaturan Output (2 Kolom) ---
col_mode, col_case = st.columns(2)
with col_mode:
    mode = st.selectbox(
        "Format Satuan",
        options=["Mata Uang (Rupiah)", "Angka Biasa"],
    )
with col_case:
    gaya_huruf = st.selectbox(
        "Gaya Kapitalisasi",
        options=["Huruf Awal Kapital", "KAPITAL SEMUA", "Judul (Title Case)"],
    )

# --- Tampilan Hasil Konversi ---
input_saat_ini = st.session_state.angka_input
if input_saat_ini:
    try:
        is_rupiah = mode == "Mata Uang (Rupiah)"
        angka_rapi, hasil_teks = konversi_terbilang(
            input_saat_ini, mode_rupiah=is_rupiah, gaya_huruf=gaya_huruf
        )

        st.markdown(
            f"""
<div class="result-card">
    <div class="result-label">Hasil Terbilang</div>
    <div class="result-number-preview">Nominal: {html.escape(angka_rapi)}</div>
    <p class="result-text">"{html.escape(hasil_teks)}"</p>
</div>
""",
            unsafe_allow_html=True,
        )

        # Fitur salin teks instan
        st.caption("Klik ikon salin di pojok kanan kotak berikut untuk menyalin teks:")
        st.code(hasil_teks, language=None)

        # Simpan ke riwayat jika berbeda dari entri terakhir
        item_baru = (angka_rapi, hasil_teks)
        if not st.session_state.riwayat or st.session_state.riwayat[0] != item_baru:
            st.session_state.riwayat.insert(0, item_baru)
            st.session_state.riwayat = st.session_state.riwayat[:5]

    except ValueError as err:
        st.error(f"⚠️ {err}")

# --- Bagian Riwayat & Panduan ---
if st.session_state.riwayat:
    with st.expander("🕒 Riwayat Konversi Terakhir", expanded=False):
        for nominal, teks in st.session_state.riwayat:
            st.markdown(f"**{nominal}** → *{teks}*")

with st.expander("📘 Aturan Format Penulisan Angka"):
    st.markdown(
        """
        * **Pemisah Ribuan:** Gunakan tanda titik (`.`) setiap 3 digit, misalnya `100.000` atau `2.500.000` (tanpa titik juga tetap diterima).
        * **Pemisah Desimal:** Gunakan tanda koma (`,`), misalnya `12,05` dibaca *Dua belas koma nol lima*.
        * **Bilangan Negatif:** Awali dengan tanda minus (`-`), misalnya `-50.000` dibaca *Minus lima puluh ribu*.
        * **Batas Maksimal:** Mendukung konversi hingga skala **999 Kuadriliun**.
        """
    )

st.markdown(
    """
<div class="footer-note">
    Aplikasi Konversi Angka ke Terbilang Bahasa Indonesia • Dibuat dengan Python & Streamlit
</div>
""",
    unsafe_allow_html=True,
)
