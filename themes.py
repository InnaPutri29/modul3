import streamlit as st

# Judul utama aplikasi
st.title("🎨 Kustomisasi Tema di Streamlit")
st.markdown("---")

# Menggunakan kolom untuk tata letak yang lebih rapi
col1, col2 = st.columns(2)

with col1:
    st.header("Bagian Kiri")
    st.write("Ini adalah teks di kolom pertama.")
    st.button("Tombol Utama")

with col2:
    st.header("Bagian Kanan")
    st.write("Ini adalah teks di kolom kedua.")
    st.slider("Pilih Nilai", 0, 100)

st.markdown("---")

# Menambahkan sidebar
st.sidebar.header("Sidebar")
st.sidebar.write("Ini adalah teks di sidebar. Warnanya akan mengikuti `secondaryBackgroundColor`.")

# Menampilkan informasi tambahan
st.info("Aplikasi ini menggunakan tema kustom dari file `config.toml`.")