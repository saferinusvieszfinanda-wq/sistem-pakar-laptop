import streamlit as st
import pandas as pd

# Konfigurasi Halaman
st.set_page_config(
    page_title="Sistem Pakar Hardware Laptop",
    page_icon="💻",
    layout="wide"
)

# ==============================================================================
# 1. BASIS PENGETAHUAN (KNOWLEDGE BASE)
# ==============================================================================
GEJALA = {
    "G01": "Laptop mati total saat tombol power ditekan",
    "G02": "Lampu indikator charger tidak menyala saat adaptor dicolokkan",
    "G03": "Kipas berputar dan lampu hidup, tetapi layar gelap (blank)",
    "G04": "Terdengar bunyi beep berulang saat laptop dinyalakan",
    "G05": "Layar bergaris, berkedip, atau tampilan pecah",
    "G06": "Suhu bodi sangat panas dan kipas berbunyi bising",
    "G07": "Laptop sering mati mendadak saat sedang digunakan",
    "G08": "Muncul pesan 'No Bootable Device' atau gagal masuk OS",
    "G09": "Beberapa tombol keyboard tidak berfungsi atau mengetik sendiri",
    "G10": "Baterai cepat habis atau persentase tidak bertambah saat diisi",
}

DIAGNOSA_TERPISAH = {
    "D01": {
        "nama": "Indikasi Gangguan Jalur Daya / Tombol Power",
        "solusi": "Lakukan power reset (tahan tombol power 15 detik tanpa charger) atau cek konektor fleksibel tombol power."
    },
    "D02": {
        "nama": "Indikasi Kerusakan Adaptor Charger / Kabel Power",
        "solusi": "Periksa kabel adaptor dan coba gunakan charger lain dengan voltase/ampere yang sesuai."
    },
    "D03": {
        "nama": "Indikasi Gangguan Output Tampilan (No Display)",
        "solusi": "Uji sambungkan laptop ke monitor eksternal via kabel HDMI untuk memisahkan masalah layar vs mesin."
    },
    "D04": {
        "nama": "Indikasi Error POST BIOS (Gangguan Memori/Hardware)",
        "solusi": "Catat pola bunyi beep (panjang/pendek) dan periksa pemasangan komponen internal seperti RAM."
    },
    "D05": {
        "nama": "Indikasi Kerusakan Fisik Panel LCD atau Kabel Fleksibel",
        "solusi": "Gerakkan engsel layar perlahan; jika garis berubah, kemungkinan kabel fleksibel longgar/putus."
    },
    "D06": {
        "nama": "Indikasi Sirkulasi Pendingin Terhambat (Debu Menumpuk)",
        "solusi": "Bersihkan ventilasi udara dan bilah kipas dari debu menggunakan kuas halus atau compressed air."
    },
    "D07": {
        "nama": "Indikasi Ketidakstabilan Sistem / Proteksi Suhu Berlebih",
        "solusi": "Cek suhu prosesor melalui aplikasi monitor suhu dan pastikan laptop digunakan di permukaan datar."
    },
    "D08": {
        "nama": "Indikasi Kerusakan Storage (SSD/HDD) atau Sistem Boot",
        "solusi": "Masuk ke menu BIOS untuk mengecek apakah SSD/HDD masih terdeteksi oleh sistem."
    },
    "D09": {
        "nama": "Indikasi Kerusakan Modul Keyboard",
        "solusi": "Bersihkan sela tombol keyboard atau gunakan keyboard USB eksternal sementara."
    },
    "D10": {
        "nama": "Indikasi Penurunan Kesehatan Baterai (Degradasi Sel)",
        "solusi": "Cek kondisi baterai lewat terminal dengan perintah 'powercfg /batteryreport'."
    },
}

DIAGNOSA_GABUNGAN = {
    "K01": {
        "nama": "Kerusakan IC Power Motherboard / Jalur DC-In",
        "solusi": "Adaptor tidak menyuplai daya dan mesin mati total; perlu pengecekan jalur tegangan IC power oleh teknisi."
    },
    "K02": {
        "nama": "Kerusakan Modul RAM atau Slot RAM Kotor",
        "solusi": "Layar blank disertai bunyi beep menandakan kegagalan deteksi RAM. Bersihkan pin RAM dengan penghapus karet."
    },
    "K03": {
        "nama": "Kerusakan Chipset GPU (VGA) atau Kabel LVDS/eDP",
        "solusi": "Layar blank/bergaris meski mesin menyala; periksa kabel fleksibel layar atau lakukan pengecekan chip GPU."
    },
    "K04": {
        "nama": "Overheating Kritis (Thermal Paste Kering & Heatsink Kotor)",
        "solusi": "Panas berlebih memicu auto-shutdown. Bongkar heatsink, bersihkan debu, dan ganti thermal paste prosesor."
    },
    "K05": {
        "nama": "Baterai Drop Total / Short Circuit pada Jalur Baterai",
        "solusi": "Lepas baterai internal (jika memungkinkan) lalu coba nyalakan laptop hanya menggunakan adaptor charger."
    },
}

RULES = [
    # Aturan Gejala Terpisah (1 Premis)
    {"id": "R01", "if": ["G01"], "then": "D01", "tipe": "Terpisah", "ket": "Gejala tunggal mati total"},
    {"id": "R02", "if": ["G02"], "then": "D02", "tipe": "Terpisah", "ket": "Gejala tunggal indikator charger mati"},
    {"id": "R03", "if": ["G03"], "then": "D03", "tipe": "Terpisah", "ket": "Gejala tunggal layar blank"},
    {"id": "R04", "if": ["G04"], "then": "D04", "tipe": "Terpisah", "ket": "Gejala tunggal bunyi beep"},
    {"id": "R05", "if": ["G05"], "then": "D05", "tipe": "Terpisah", "ket": "Gejala tunggal layar bergaris/pecah"},
    {"id": "R06", "if": ["G06"], "then": "D06", "tipe": "Terpisah", "ket": "Gejala tunggal suhu panas"},
    {"id": "R07", "if": ["G07"], "then": "D07", "tipe": "Terpisah", "ket": "Gejala tunggal mati mendadak"},
    {"id": "R08", "if": ["G08"], "then": "D08", "tipe": "Terpisah", "ket": "Gejala tunggal no bootable device"},
    {"id": "R09", "if": ["G09"], "then": "D09", "tipe": "Terpisah", "ket": "Gejala tunggal keyboard bermasalah"},
    {"id": "R10", "if": ["G10"], "then": "D10", "tipe": "Terpisah", "ket": "Gejala tunggal baterai bermasalah"},

    # Aturan Fakta Antara & Gejala Gabungan (2+ Premis)
    {"id": "R11", "if": ["G01", "G02"], "then": "F01", "tipe": "Fakta Antara", "ket": "Gangguan suplai daya utama"},
    {"id": "R12", "if": ["F01"],        "then": "K01", "tipe": "Gabungan",     "ket": "Kesimpulan kerusakan jalur daya utama"},
    {"id": "R13", "if": ["G03", "G04"], "then": "K02", "tipe": "Gabungan",     "ket": "Kombinasi layar blank + beep -> RAM"},
    {"id": "R14", "if": ["G03", "G05"], "then": "K03", "tipe": "Gabungan",     "ket": "Kombinasi layar blank + bergaris -> GPU/LCD"},
    {"id": "R15", "if": ["G06", "G07"], "then": "K04", "tipe": "Gabungan",     "ket": "Kombinasi panas + mati mendadak -> Overheating"},
    {"id": "R16", "if": ["G01", "G10"], "then": "K05", "tipe": "Gabungan",     "ket": "Kombinasi mati total + baterai drop -> Short baterai"},
]


# ==============================================================================
# 2. MESIN INFERENSI (FORWARD CHAINING)
# ==============================================================================
def forward_chaining(fakta_awal):
    working_memory = set(fakta_awal)
    jejak_penalaran = []

    while True:
        ada_fakta_baru = False
        for rule in RULES:
            if all(p in working_memory for p in rule["if"]) and rule["then"] not in working_memory:
                working_memory.add(rule["then"])
                jejak_penalaran.append({
                    "Aturan": rule["id"],
                    "Kategori": rule["tipe"],
                    "Premis (IF)": " AND ".join(rule["if"]),
                    "Konklusi (THEN)": rule["then"],
                    "Keterangan": rule["ket"]
                })
                ada_fakta_baru = True
        if not ada_fakta_baru:
            break

    hasil_gabungan = [k for k in DIAGNOSA_GABUNGAN if k in working_memory]
    hasil_terpisah = [d for d in DIAGNOSA_TERPISAH if d in working_memory]
    return hasil_gabungan, hasil_terpisah, jejak_penalaran


def reset_pilihan():
    for kode in GEJALA:
        st.session_state[kode] = False


# ==============================================================================
# 3. ANTARMUKA PENGGUNA (STREAMLIT GUI)
# ==============================================================================
st.title("💻 Sistem Pakar Diagnosa Kerusakan Hardware Laptop")
st.caption("Proyek Mini Pengantar Kecerdasan Buatan • Metode Inferensi: **Forward Chaining**")

# Sidebar Informasi
with st.sidebar:
    st.header("Tentang Aplikasi")
    st.write(
        "Aplikasi ini menggunakan metode **Forward Chaining** (penalaran maju) "
        "untuk menarik kesimpulan kerusakan hardware laptop berdasarkan fakta gejala yang dipilih."
    )
    st.markdown("---")
    st.subheader("Panduan Penggunaan")
    st.markdown(
        "- **Mode Terpisah:** Centang 1 gejala (atau beberapa gejala lintas komponen) untuk melihat indikasi per komponen.\n"
        "- **Mode Gabungan:** Centang kombinasi gejala yang saling berkaitan (misal `G03` + `G04`) untuk mendapatkan diagnosa spesifik."
    )
    st.markdown("---")
    st.info("Contoh Kombinasi Uji:\n- `G01` + `G02` (IC Power)\n- `G03` + `G04` (RAM)\n- `G06` + `G07` (Overheating)")

# Tab Navigasi Utama
tab_diagnosa, tab_rules = st.tabs(["🔍 Diagnosa Kerusakan", "📚 Basis Pengetahuan (Aturan IF-THEN)"])

with tab_diagnosa:
    st.subheader("1. Pilih Gejala yang Dialami Laptop")
    st.write("Anda dapat mencentang satu gejala saja maupun menggabungkan beberapa gejala sekaligus:")

    # Membagi daftar gejala menjadi 2 kolom agar rapi
    col1, col2 = st.columns(2)
    daftar_kode = list(GEJALA.keys())
    titik_tengah = len(daftar_kode) // 2

    with col1:
        for kode in daftar_kode[:titik_tengah]:
            st.checkbox(f"**[{kode}]** {GEJALA[kode]}", key=kode)

    with col2:
        for kode in daftar_kode[titik_tengah:]:
            st.checkbox(f"**[{kode}]** {GEJALA[kode]}", key=kode)

    # Tombol Aksi
    btn_col1, btn_col2, _ = st.columns([1, 1, 4])
    with btn_col1:
        proses = st.button("🔎 Diagnosa Sekarang", type="primary", use_container_width=True)
    with btn_col2:
        st.button("🔄 Reset Pilihan", on_click=reset_pilihan, use_container_width=True)

    st.markdown("---")

    # Eksekusi dan Tampilan Hasil
    fakta_terpilih = [kode for kode in GEJALA if st.session_state.get(kode, False)]

    if proses:
        if not fakta_terpilih:
            st.warning("⚠️ Silakan centang minimal satu gejala terlebih dahulu sebelum melakukan diagnosa.")
        else:
            st.subheader("2. Hasil Analisis Sistem Pakar")
            st.write(f"**Gejala Terpilih ({len(fakta_terpilih)}):** `{', '.join(fakta_terpilih)}`")

            gabungan, terpisah, trace = forward_chaining(fakta_terpilih)

            # Tampilkan Diagnosa Gabungan
            st.markdown("#### 🎯 Diagnosa Gabungan (Kombinasi Gejala)")
            if gabungan:
                for k in gabungan:
                    with st.container(border=True):
                        st.error(f"**[{k}] {DIAGNOSA_GABUNGAN[k]['nama']}**")
                        st.write(f"**Saran Penanganan:** {DIAGNOSA_GABUNGAN[k]['solusi']}")
            else:
                st.info("Tidak ditemukan pola kombinasi gejala khusus. Lihat hasil diagnosa terpisah di bawah ini.")

            # Tampilkan Diagnosa Terpisah
            st.markdown("#### 🧩 Diagnosa Terpisah (Indikasi per Masing-Masing Gejala)")
            for d in terpisah:
                with st.container(border=True):
                    st.warning(f"**[{d}] {DIAGNOSA_TERPISAH[d]['nama']}**")
                    st.write(f"**Saran Penanganan:** {DIAGNOSA_TERPISAH[d]['solusi']}")

            # Tampilkan Jejak Penalaran (Inference Trace)
            with st.expander("⚙️ Lihat Jejak Penalaran Mesin Inferensi (Forward Chaining Trace)"):
                st.write("Urutan aturan yang terpicu dari fakta awal menuju kesimpulan:")
                df_trace = pd.DataFrame(trace)
                st.dataframe(df_trace, use_container_width=True, hide_index=True)

with tab_rules:
    st.subheader("Daftar Aturan Produksi (IF-THEN Rules)")
    st.write("Tabel berikut merupakan basis pengetahuan yang tertanam di dalam mesin inferensi:")
    
    data_rules = [
        {
            "Kode Aturan": r["id"],
            "Tipe": r["tipe"],
            "Premis (IF)": " AND ".join(r["if"]),
            "Konklusi (THEN)": r["then"],
            "Keterangan": r["ket"]
        }
        for r in RULES
    ]
    st.dataframe(pd.DataFrame(data_rules), use_container_width=True, hide_index=True)
    