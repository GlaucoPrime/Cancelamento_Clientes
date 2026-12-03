
import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(
    page_title="Análise de Cancelamento",
    page_icon="📊",
    layout="wide"
)

# Título
st.title("📊 Análise de Cancelamento de Clientes")

st.write("""
Dashboard interativo para análise de cancelamento de clientes,
exploração de dados e identificação de possíveis padrões.
""")

# Carregamento dos dados
arquivo = st.file_uploader(
    "Envie a base de dados CSV",
    type=["csv"]
)

if arquivo is not None:
    dados = pd.read_csv(arquivo)

    st.success("Dados carregados com sucesso!")

    # Indicadores
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total de registros", len(dados))

    with col2:
        st.metric("Total de colunas", len(dados.columns))

    # Visualização
    st.subheader("Visualização dos dados")
    st.dataframe(dados, use_container_width=True)

    # Informações
    st.subheader("Informações da base")
    st.write(dados.describe(include="all"))

else:
    st.info("Envie um arquivo CSV para começar a análise.")
