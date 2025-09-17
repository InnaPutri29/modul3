import streamlit as st
import time

@st.cache_data
def my_slow_function(x, y):
    # Simulasi proses lambat
    time.sleep(3)
    return x + y

st.write("Hasil penjumlahan (butuh 3 detik hanya sekali saja):")
st.write(my_slow_function(5, 10))   # pertama kali: lambat
st.write(my_slow_function(5, 10))   # kedua kali: instan (cache dipakai)
