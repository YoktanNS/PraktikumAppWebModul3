import streamlit as st

st.title("🎨 Demo Kustomisasi Tema di Streamlit")

st.write("Tema ini menggunakan konfigurasi dari file `.streamlit/config.toml`.")

# Widget yang berbeda untuk demo
# Menggunakan text_area untuk nama, yang lebih cocok untuk input panjang
# tetapi juga bisa digunakan untuk satu baris nama.
name = st.text_area("Masukkan nama kamu:", height=50)

# Menggunakan number_input untuk umur, yang mencegah input non-numerik
# dan memberikan kontrol yang lebih tepat.
age = st.number_input("Pilih umur:", min_value=0, max_value=100, value=20, step=1)

if st.button("Tampilkan"):
    # Memastikan nama tidak kosong sebelum menampilkan pesan sukses
    if name.strip() != "":
        st.success(f"Halo {name}, umur kamu {age} tahun!")
    else:
        st.warning("Silakan masukkan nama kamu terlebih dahulu.")

st.info("Coba ubah warna tema di config.toml lalu jalankan ulang `streamlit run app.py`.")