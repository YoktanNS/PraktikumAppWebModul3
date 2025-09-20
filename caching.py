import streamlit as st
import time
import pandas as pd
import numpy as np

# @st.cache_data caches the function's return value.
@st.cache_data
def my_slow_function(iterations):
    """Simulasi perhitungan yang lambat."""
    st.info(f"Menjalankan my_slow_function... (lambat)")
    time.sleep(2)
    result = np.sum(np.arange(iterations) ** 2)
    return result

# @st.cache_data juga berfungsi untuk data fetching dan pemrosesan.
@st.cache_data
def fetch_and_clean_data(source):
    """Simulasi mengambil dan membersihkan data."""
    st.info(f"Mengambil dan membersihkan data... (lambat)")
    time.sleep(3)
    
    data = {
        'product_id': ['A1', 'A2', 'A3', 'A4'],
        'sales': [150, 250, 100, 300],
        'region': ['East', 'West', 'East', 'North']
    }
    df = pd.DataFrame(data)
    
    df['sales_per_region'] = df.groupby('region')['sales'].transform('sum')
    return df

# UI Streamlit
st.title("Demo Cache di Streamlit")

st.subheader("Contoh my_slow_function")
st.write("Hasil dari simulasi perhitungan yang berat:")
st.write(my_slow_function(1000000))

st.subheader("Contoh fetch_and_clean_data")
st.write("DataFrame yang disimulasikan:")
df = fetch_and_clean_data("simulated_database_api")
st.dataframe(df)

st.info("Jalankan ulang aplikasi dan perhatikan bahwa fungsi-fungsi ini akan berjalan lebih cepat karena hasilnya sudah di-cache.")
