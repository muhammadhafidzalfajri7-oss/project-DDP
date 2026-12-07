import streamlit as st
from datetime import datetime

# ==========================================
# PENGATURAN APLIKASI
# ==========================================

st.set_page_config(
    page_title="DNF Coffee & Eatery",
    page_icon="☕",
    layout="wide"
)

# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "halaman": "login",
    "user": None,
    "keranjang": [],
    "penjualan_harian": [],
    "transaksi_terakhir": None,
    "kategori_terpilih": "☕ Kopi"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# DATA MENU
# ==========================================

menu = {
    "☕ Kopi": {
        "Cappuccino": {
            "harga": 18000,
            "gambar": "https://images.unsplash.com/photo-1572442388796-11668a67e53d?w=400"
        },
        "Iced Latte": {
            "harga": 19000,
            "gambar": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400"
        },
        "Mocha": {
            "harga": 22000,
            "gambar": "https://images.unsplash.com/photo-1578314675249-a6910f80cc4e?w=400"
        },
        "Kopi Susu Gula Aren": {
            "harga": 15000,
            "gambar": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=400"
        }
    },

    "🍗 Ayam & Seblak": {
        "Nasi Ayam Geprek": {
            "harga": 18000,
            "gambar": "https://images.pexels.com/photos/28041439/pexels-photo-28041439.jpeg"
        },
        "Nasi Ayam Penyet": {
            "harga": 20000,
            "gambar": "https://images.pexels.com/photos/37614617/pexels-photo-37614617.jpeg"
        },
        "Seblak Komplit": {
            "harga": 28000,
            "gambar": "https://images.pexels.com/photos/40867488/pexels-photo-40867488.jpeg"
        },
        "Seblak Kuah Sosis": {
            "harga": 18000,
            "gambar": "https://media.istockphoto.com/id/1936154206/photo/seblak-bandung.jpg?b=1&s=612x612&w=0&k=20&c=kkg72biiGZanQOZmhsGEVer1lMabxv6BjFATzTn8Pjs="
        }
    },

    "🍜 Ramen": {
        "Ramen Ayam": {
            "harga": 25000,
            "gambar": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400"
        },
        "Ramen Seafood": {
            "harga": 32000,
            "gambar": "https://images.pexels.com/photos/15873246/pexels-photo-15873246.jpeg"
        },
        "Ramen Pedas": {
            "harga": 28000,
            "gambar": "https://images.pexels.com/photos/37105559/pexels-photo-37105559.jpeg"
        }
    },

    "🍹 Jus & Minuman": {
        "Jus Alpukat": {
            "harga": 15000,
            "gambar": "https://images.pexels.com/photos/10066835/pexels-photo-10066835.jpeg"
        },
        "Jus Mangga": {
            "harga": 15000,
            "gambar": "https://images.pexels.com/photos/5817627/pexels-photo-5817627.jpeg"
        },
        "Es Teh Manis": {
            "harga": 5000,
            "gambar": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=400"
        },
        "Es Jeruk": {
            "harga": 8000,
            "gambar": "https://images.pexels.com/photos/6063291/pexels-photo-6063291.jpeg"
        }
    },

    "🍪 Snack Indomaret": {
        "Choco Pie": {
            "harga": 7000,
            "gambar": "https://media.istockphoto.com/id/531174757/photo/chocolates.jpg?b=1&s=612x612&w=0&k=20&c=kElILbQ-RBvVTeSviCL_oxH1Ii9X4KPDMVTXWVUHMNU="
        },
        "Keripik Kentang": {
            "harga": 8000,
            "gambar": "https://images.unsplash.com/photo-1566478989037-eec170784d0b?w=400"
        },
        "Biskuit Coklat": {
            "harga": 6000,
            "gambar": "https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=400"
        },
        "Wafer": {
            "harga": 5000,
            "gambar": "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=400"
        }
    }
}

# ==========================================
# CSS TAMPILAN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background-color: #1E120B;
    color: white;
}

h1, h2, h3, h4, p, label {
    color: white;
}

div[data-testid="stMetric"] {
    background: #2C1A10;
    padding: 18px;
    border-radius: 12px;
}

.menu-card {
    background: #2C1A10;
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 10px;
}

.price-text {
    color: #E8B86D;
    font-size: 19px;
    font-weight: bold;
}

.banner {
    background: linear-gradient(90deg, #4A2C1A, #8B5A2B);
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 20px;
}

.stButton button {
    background-color: #8B5A2B;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

.stButton button:hover {
    background-color: #CD853F;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #2C1A10;
}
[data-testid="stImage"] img {
    height: 220px;
    object-fit: cover;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNGSI FORMAT RUPIAH
# ==========================================

def rupiah(angka):
    return f"Rp {angka:,.0f}".replace(",", ".")


# ==========================================
# NAVIGASI
# ==========================================

def navigasi():

    st.sidebar.title("☕ DNF Coffee")
    st.sidebar.write(f"Halo, {st.session_state.user}!")

    if st.sidebar.button("🏠 Beranda", use_container_width=True):
        st.session_state.halaman = "beranda"
        st.rerun()

    if st.sidebar.button("🛒 Keranjang", use_container_width=True):
        st.session_state.halaman = "keranjang"
        st.rerun()

    if st.sidebar.button("💳 Pembayaran", use_container_width=True):
        st.session_state.halaman = "pembayaran"
        st.rerun()

    if st.sidebar.button("📊 Data Penjualan", use_container_width=True):
        st.session_state.halaman = "penjualan"
        st.rerun()

    st.sidebar.divider()

    if st.sidebar.button("🚪 Keluar", use_container_width=True):
        st.session_state.user = None
        st.session_state.keranjang = []
        st.session_state.halaman = "login"
        st.rerun()


# ==========================================
# HALAMAN LOGIN
# ==========================================

def halaman_login():

    st.markdown("""
    <div class="banner" style="text-align:center; padding:40px;">
        <h1 style="font-size:55px;">☕</h1>
        <h1 style="color:#E8B86D;">DNF Coffee & Eatery</h1>
        <p>Your perfect meal, delivered to you</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        st.subheader("Selamat Datang!")

        email = st.text_input(
            "Masukkan Email Gmail",
            placeholder="contoh@gmail.com"
        )

        if st.button("🔑 Masuk", use_container_width=True):

            if email.endswith("@gmail.com") and len(email) > 10:
                st.session_state.user = email.split("@")[0]
                st.session_state.halaman = "beranda"
                st.rerun()
            else:
                st.error("Masukkan alamat Gmail yang benar!")

        if st.button("👤 Masuk sebagai Tamu", use_container_width=True):
            st.session_state.user = "Tamu"
            st.session_state.halaman = "beranda"
            st.rerun()


# ==========================================
# HALAMAN BERANDA
# ==========================================

def halaman_beranda():

    navigasi()

    st.title("☕ DNF Coffee & Eatery")

    st.write(f"Selamat datang, {st.session_state.user}!")

    st.markdown("""
    <div class="banner">
        <h2 style="color:#E8B86D;">Your perfect meal, delivered to you!</h2>
        <p>Nikmati makanan dan minuman favoritmu.</p>
        <h3>🎉 Promo spesial diskon 10%</h3>
        <p>Gunakan kode promo DNF10 saat pembayaran.</p>
    </div>
    """, unsafe_allow_html=True)

    # PENCARIAN MENU

    st.subheader("🔍 Cari Menu")

    pencarian = st.text_input(
        "Cari makanan atau minuman",
        placeholder="Contoh: Ramen, Cappuccino, Seblak...",
        label_visibility="collapsed"
    )

    if pencarian:

        st.subheader("Hasil Pencarian")

        ditemukan = False

        for kategori, daftar in menu.items():

            for nama, data in daftar.items():

                if pencarian.lower() in nama.lower():

                    ditemukan = True

                    col1, col2 = st.columns([1, 2])

                    with col1:
                        st.image(data["gambar"], use_container_width=True)

                    with col2:
                        st.write(f"**{nama}**")
                        st.write(rupiah(data["harga"]))

                        if st.button(
                            "➕ Tambah",
                            key=f"cari_{nama}",
                            use_container_width=True
                        ):
                            st.session_state.keranjang.append({
                                "nama": nama,
                                "harga": data["harga"]
                            })
                            st.toast(f"{nama} berhasil ditambahkan!")
                            st.rerun()

        if not ditemukan:
            st.warning("Menu tidak ditemukan. Coba kata kunci lain.")

        return

    # KATEGORI

    st.subheader("📂 Kategori Menu")

    kategori_list = list(menu.keys())

    kolom = st.columns(5)

    for i, kategori in enumerate(kategori_list):

        with kolom[i]:

            if st.button(
                kategori,
                key=f"kategori_{i}",
                use_container_width=True
            ):
                st.session_state.kategori_terpilih = kategori

    aktif = st.session_state.kategori_terpilih

    st.subheader(aktif)

    # DAFTAR MENU

    daftar_item = menu[aktif]

    kolom = st.columns(2)

    for idx, (nama, data) in enumerate(daftar_item.items()):

        with kolom[idx % 2]:

            st.image(
                data["gambar"],
                use_container_width=True
            )

            st.markdown(f"**{nama}**")

            st.markdown(
                f"<p class='price-text'>{rupiah(data['harga'])}</p>",
                unsafe_allow_html=True
            )

            if st.button(
                "➕ Tambah ke Keranjang",
                key=f"menu_{nama}",
                use_container_width=True
            ):

                st.session_state.keranjang.append({
                    "nama": nama,
                    "harga": data["harga"]
                })

                st.toast(f"{nama} ditambahkan!")
                st.rerun()


# ==========================================
# HALAMAN KERANJANG
# ==========================================

def halaman_keranjang():

    navigasi()

    st.title("🛒 Keranjang Pesanan")

    if not st.session_state.keranjang:

        st.info("Keranjang masih kosong. Yuk pilih menu!")

    else:

        total = 0

        for idx, item in enumerate(st.session_state.keranjang):

            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:
                st.write(f"**{item['nama']}**")

            with col2:
                st.write(rupiah(item["harga"]))

            with col3:

                if st.button("🗑️", key=f"hapus_{idx}"):
                    st.session_state.keranjang.pop(idx)
                    st.rerun()

            total += item["harga"]

        st.divider()

        st.subheader(f"Total: {rupiah(total)}")

        if st.button("💳 Lanjut Pembayaran", use_container_width=True):
            st.session_state.halaman = "pembayaran"
            st.rerun()


# ==========================================
# HALAMAN PEMBAYARAN
# ==========================================

def halaman_pembayaran():

    navigasi()

    st.title("💳 Pembayaran")

    if not st.session_state.keranjang:

        st.warning("Keranjang masih kosong!")
        return

    total = sum(
        item["harga"] for item in st.session_state.keranjang
    )

    st.subheader("📋 Ringkasan Pesanan")

    for item in st.session_state.keranjang:
        st.write(f"{item['nama']} — {rupiah(item['harga'])}")

    st.divider()

    st.write(f"Subtotal: {rupiah(total)}")

    # PROMO

    st.subheader("🎁 Kode Promo")

    kode = st.text_input(
        "Masukkan kode promo",
        placeholder="Masukkan DNF10",
        key="kode_promo"
    )

    diskon = 0

    if kode.strip().upper() == "DNF10":
        diskon = int(total * 0.10)
        st.success("🎉 Promo berhasil! Diskon 10%")

    elif kode.strip():
        st.error("Kode promo tidak valid!")

    total_bayar = total - diskon

    st.write(f"Diskon: {rupiah(diskon)}")

    st.markdown(
        f"<h2 style='color:#E8B86D;'>Total: {rupiah(total_bayar)}</h2>",
        unsafe_allow_html=True
    )

    st.divider()

    # METODE PEMBAYARAN

    st.subheader("💳 Metode Pembayaran")

    metode = st.radio(
        "Pilih metode pembayaran:",
        ["QRIS", "Transfer Bank", "Tunai"]
    )

    uang_bayar = 0

    if metode == "QRIS":

        st.info("QRIS simulasi DNF Coffee & Eatery")

        st.image(
            "https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=DNF-COFFEE-EATERY",
            width=200
        )

        st.caption(
            "QR ini hanya contoh tampilan dan belum dapat menerima pembayaran."
        )

    elif metode == "Transfer Bank":

        st.info("Pembayaran transfer bank (simulasi).")

        st.write("Silakan gunakan rekening resmi toko setelah tersedia.")

    elif metode == "Tunai":

        uang_bayar = st.number_input(
            "Masukkan uang pembayaran",
            min_value=0,
            step=1000
        )

        if uang_bayar >= total_bayar:
            st.success(
                f"Kembalian: {rupiah(uang_bayar - total_bayar)}"
            )
        else:
            st.warning("Uang pembayaran belum mencukupi.")

    st.divider()

    if st.button(
        "✅ Konfirmasi Pembayaran",
        use_container_width=True
    ):

        if metode == "Tunai" and uang_bayar < total_bayar:

            st.error("Uang pembayaran tidak mencukupi!")

        else:

            sekarang = datetime.now()

            transaksi = {
                "tanggal": sekarang.strftime("%d/%m/%Y"),
                "waktu": sekarang.strftime("%H:%M:%S"),
                "total": total_bayar,
                "subtotal": total,
                "diskon": diskon,
                "metode": metode,
                "jumlah_menu": len(st.session_state.keranjang),
                "items": st.session_state.keranjang.copy(),
                "pelanggan": st.session_state.user
            }

            st.session_state.penjualan_harian.append(transaksi)

            st.session_state.transaksi_terakhir = transaksi

            st.session_state.keranjang = []

            st.session_state.halaman = "struk"

            st.rerun()


# ==========================================
# HALAMAN STRUK
# ==========================================

def halaman_struk():

    navigasi()

    transaksi = st.session_state.transaksi_terakhir

    if not transaksi:
        st.warning("Belum ada transaksi.")
        return

    st.balloons()

    st.success("🎉 Pembayaran berhasil!")

    st.markdown("""
    <div style="
        background:#2C1A10;
        padding:25px;
        border-radius:15px;
        text-align:center;
        border:2px dashed #E8B86D;
    ">
        <h1>☕</h1>
        <h2 style="color:#E8B86D;">DNF Coffee & Eatery</h2>
        <p>STRUK PEMBELIAN</p>
    </div>
    """, unsafe_allow_html=True)

    st.write(f"Nama pelanggan: {transaksi['pelanggan']}")
    st.write(f"Tanggal: {transaksi['tanggal']}")
    st.write(f"Waktu: {transaksi['waktu']}")

    st.divider()

    for item in transaksi["items"]:
        st.write(
            f"{item['nama']} — {rupiah(item['harga'])}"
        )

    st.divider()

    st.write(f"Subtotal: {rupiah(transaksi['subtotal'])}")
    st.write(f"Diskon: {rupiah(transaksi['diskon'])}")

    st.subheader(
        f"Total: {rupiah(transaksi['total'])}"
    )

    st.write(f"Metode pembayaran: {transaksi['metode']}")

    st.divider()

    st.write("Terima kasih telah berbelanja! ❤️")

    if st.button("🏠 Kembali ke Beranda", use_container_width=True):

        st.session_state.transaksi_terakhir = None
        st.session_state.kode_promo = ""
        st.session_state.halaman = "beranda"

        st.rerun()


# ==========================================
# HALAMAN DATA PENJUALAN HARIAN
# ==========================================

def halaman_penjualan():

    navigasi()

    st.title("📊 Data Penjualan Harian")

    hari_ini = datetime.now().strftime("%d/%m/%Y")

    data_hari_ini = [
        x for x in st.session_state.penjualan_harian
        if x["tanggal"] == hari_ini
    ]

    jumlah_transaksi = len(data_hari_ini)

    pendapatan = sum(
        x["total"] for x in data_hari_ini
    )

    jumlah_menu = sum(
        x["jumlah_menu"] for x in data_hari_ini
    )

    # RINGKASAN PENJUALAN

    st.subheader(f"Penjualan tanggal {hari_ini}")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Transaksi",
        jumlah_transaksi
    )

    col2.metric(
        "Pendapatan",
        rupiah(pendapatan)
    )

    col3.metric(
        "Menu Terjual",
        jumlah_menu
    )

    st.divider()

    # RIWAYAT TRANSAKSI

    st.subheader("📋 Riwayat Penjualan")

    if data_hari_ini:

        for idx, transaksi in enumerate(data_hari_ini):

            with st.expander(
                f"Transaksi {idx + 1} - {transaksi['waktu']}"
            ):

                st.write(
                    f"Pelanggan: {transaksi['pelanggan']}"
                )

                for item in transaksi["items"]:
                    st.write(
                        f"- {item['nama']} ({rupiah(item['harga'])})"
                    )

                st.write(
                    f"Metode: {transaksi['metode']}"
                )

                st.write(
                    f"Total: {rupiah(transaksi['total'])}"
                )

    else:

        st.info("Belum ada penjualan hari ini.")

    st.divider()

    # RINGKASAN MENU TERJUAL

    st.subheader("🏆 Menu Paling Banyak Terjual")

    jumlah_per_menu = {}

    for transaksi in data_hari_ini:

        for item in transaksi["items"]:

            nama = item["nama"]

            jumlah_per_menu[nama] = (
                jumlah_per_menu.get(nama, 0) + 1
            )

    if jumlah_per_menu:

        menu_terlaris = sorted(
            jumlah_per_menu.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for nama, jumlah in menu_terlaris:
            st.write(f"🍽️ {nama}: {jumlah} terjual")

    else:

        st.info("Belum ada menu yang terjual.")


# ==========================================
# PENGATURAN TAMPILAN HALAMAN
# ==========================================

if st.session_state.halaman == "login":

    halaman_login()

elif st.session_state.halaman == "beranda":

    halaman_beranda()

elif st.session_state.halaman == "keranjang":

    halaman_keranjang()

elif st.session_state.halaman == "pembayaran":

    halaman_pembayaran()

elif st.session_state.halaman == "struk":

    halaman_struk()

elif st.session_state.halaman == "penjualan":

    halaman_penjualan()