import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Deteksi Anomali Jaringan", layout="centered")
st.title("Deteksi Anomali Trafik Jaringan")

model = joblib.load("model_terbaik.pkl")

FEATURE_COLS = [
    "packet_size",
    "inter_arrival_time",
    "src_port",
    "dst_port",
    "packet_count_5s",
    "mean_packet_size",
    "spectral_entropy",
    "frequency_band_energy",
    "protocol_type_TCP",
    "protocol_type_UDP",
    "src_ip_192.168.1.2",
    "src_ip_192.168.1.3",
    "dst_ip_192.168.1.5",
    "dst_ip_192.168.1.6",
    "tcp_flags_FIN",
    "tcp_flags_SYN",
    "tcp_flags_SYN-ACK",
]

st.subheader("Input Fitur Trafik")
values = {}
for col in FEATURE_COLS:
    if col.startswith(("protocol_type_", "src_ip_", "dst_ip_", "tcp_flags_")):
        values[col] = st.selectbox(col, options=[0, 1], index=0)
    else:
        values[col] = st.number_input(col, value=0.0)

if st.button("Prediksi"):
    df_input = pd.DataFrame([values])
    pred = model.predict(df_input)[0]
    label_txt = "Anomali (1.0)" if float(pred) == 1.0 else "Normal (0.0)"
    st.success(f"Hasil prediksi: {label_txt}")
