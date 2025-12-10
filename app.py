import streamlit as st
import pandas as pd

st.set_page_config(page_title="App Excel", page_icon="📊", layout="wide")

st.title("App Web baseada em Excel")

# Upload do ficheiro Excel
uploaded_file = st.file_uploader("Carrega o ficheiro Excel", type=["xlsx", "xls"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.subheader("Tabela de Dados")
    st.dataframe(df, use_container_width=True)

    st.subheader("Gráfico rápido")
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if numeric_cols:
        col = st.selectbox("Escolhe uma coluna numérica", options=numeric_cols)
        st.bar_chart(df[col])
    else:
        st.info("Não foram encontradas colunas numéricas no ficheiro.")
