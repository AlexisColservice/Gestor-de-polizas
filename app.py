
import streamlit as st
import pandas as pd
from datetime import datetime

st.title("Gestor de Pólizas de Seguro")
st.write("Subí tu archivo Excel para revisar los vencimientos de pólizas.")

archivo = st.file_uploader("Seleccioná el archivo Excel", type=["xlsx"])

if archivo:
    df = pd.read_excel(archivo, engine="openpyxl")
    df.columns = df.columns.str.upper()
    columnas = ["CLIENTE", "DOMINIO", "MODELO", "VENCIMIENTO"]
    df = df[[col for col in columnas if col in df.columns]]
    df = df.dropna(subset=["VENCIMIENTO"])
    df["VENCIMIENTO"] = pd.to_datetime(df["VENCIMIENTO"], errors="coerce")

    hoy = datetime.today().date()
    vencen_hoy = df[df["VENCIMIENTO"].dt.date == hoy]

    st.subheader("Pólizas que vencen hoy")
    if not vencen_hoy.empty:
        st.dataframe(vencen_hoy)
        st.subheader("Mensajes para enviar")
        for _, row in vencen_hoy.iterrows():
            cliente = row.get("CLIENTE", "")
            dominio = row.get("DOMINIO", "")
            modelo = row.get("MODELO", "")
            mensaje = f"Hola {cliente}, te recordamos que hoy vence la póliza de seguro del vehículo {modelo} con dominio {dominio}. Si necesitás renovarla o tenés alguna consulta, estamos a disposición."
            st.write("-", mensaje)
    else:
        st.write("No hay pólizas que venzan hoy.")
