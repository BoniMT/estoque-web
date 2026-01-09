import streamlit as st
import pandas as pd

st.set_page_config(page_title="Estoque Online", layout="wide")

st.title("📦 Relatório de Estoque")

arquivo = st.file_uploader(
    "Faça upload do relatório de estoque (Excel ou CSV)",
    type=["xlsx", "csv"]
)

if arquivo:
    if arquivo.name.endswith(".csv"):
        df = pd.read_csv(arquivo)
    else:
        df = pd.read_excel(arquivo)

    st.success("Arquivo carregado com sucesso!")

    st.subheader("📊 Visualização do Estoque")
    st.dataframe(df)

    if "Quantidade" in df.columns:
        total = df["Quantidade"].sum()
        st.metric("🔢 Estoque Total", int(total))
