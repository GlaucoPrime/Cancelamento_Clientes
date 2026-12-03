
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Cancelamento de Clientes",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. MODO CLARO E NOTURNO
# ==========================================

if "modo_escuro" not in st.session_state:
    st.session_state.modo_escuro = False

with st.sidebar:
    st.title("⚙️ Configurações")

    st.session_state.modo_escuro = st.checkbox(
        "🌙 Modo noturno",
        value=st.session_state.modo_escuro
    )

modo_escuro = st.session_state.modo_escuro

if modo_escuro:
    fundo = "#111827"
    texto = "#F9FAFB"
    card = "#1F2937"
    template = "plotly_dark"
else:
    fundo = "#FFFFFF"
    texto = "#1F2937"
    card = "#F3F4F6"
    template = "plotly_white"

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {fundo};
            color: {texto};
        }}

        [data-testid="stSidebar"] {{
            background-color: {card};
        }}

        [data-testid="stMetric"] {{
            background-color: {card};
            padding: 18px;
            border-radius: 12px;
        }}

        h1, h2, h3, p, label {{
            color: {texto};
        }}
    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 3. CARREGAMENTO DA BASE DE DADOS
# ==========================================

@st.cache_data
def carregar_dados():

    pasta_projeto = Path(__file__).resolve().parent

    # Primeiro procura na raiz e na pasta original
    caminhos = [
        pasta_projeto / "cancelamentos_sample.csv",
        pasta_projeto / "Python Insights" / "cancelamentos_sample.csv"
    ]

    arquivo = next(
        (caminho for caminho in caminhos if caminho.is_file()),
        None
    )

    # Caso esteja em outra subpasta do projeto
    if arquivo is None:
        for caminho in pasta_projeto.rglob("cancelamentos_sample.csv"):
            if not any(
                pasta in {"venv", ".venv", ".git", "__pycache__"}
                for pasta in caminho.parts
            ):
                arquivo = caminho
                break

    if arquivo is None:
        raise FileNotFoundError(
            "Não encontrei o arquivo cancelamentos_sample.csv. "
            "Coloque a base na raiz do projeto ou dentro de "
            "'Python Insights'."
        )

    try:
        dados = pd.read_csv(arquivo)
    except UnicodeDecodeError:
        dados = pd.read_csv(arquivo, encoding="latin1")

    # Remover coluna sem utilidade para a análise
    dados = dados.drop(
        columns=["CustomerID"],
        errors="ignore"
    )

    # Remover registros com valores ausentes
    dados = dados.dropna()

    return dados


try:
    tabela = carregar_dados()

except FileNotFoundError as erro:
    st.error(str(erro))
    st.stop()

except Exception as erro:
    st.error(f"Erro ao carregar a base de dados: {erro}")
    st.stop()


# ==========================================
# 4. PREPARAÇÃO DOS DADOS
# ==========================================

if "cancelou" not in tabela.columns:
    st.error("A coluna 'cancelou' não foi encontrada na base.")
    st.stop()

tabela["status_cancelamento"] = tabela["cancelou"].map({
    0: "Não cancelou",
    1: "Cancelou"
})

total_clientes = len(tabela)

cancelamentos = int((tabela["cancelou"] == 1).sum())

ativos = int((tabela["cancelou"] == 0).sum())

taxa_cancelamento = (
    cancelamentos / total_clientes * 100
    if total_clientes else 0
)

taxa_ativos = (
    ativos / total_clientes * 100
    if total_clientes else 0
)


# ==========================================
# 5. CABEÇALHO
# ==========================================

st.title("📊 Análise de Cancelamento de Clientes")

st.markdown(
    """
    Dashboard para exploração de dados e identificação
    de padrões relacionados ao cancelamento de clientes.
    """
)

st.caption(
    "Base de dados: cancelamentos_sample.csv"
)

st.divider()


# ==========================================
# 6. INDICADORES PRINCIPAIS
# ==========================================

st.subheader("Visão geral")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total de clientes",
    f"{total_clientes:,}".replace(",", ".")
)

col2.metric(
    "Clientes que cancelaram",
    f"{cancelamentos:,}".replace(",", ".")
)

col3.metric(
    "Clientes ativos",
    f"{ativos:,}".replace(",", ".")
)

col4.metric(
    "Taxa de cancelamento",
    f"{taxa_cancelamento:.2f}%"
)


# ==========================================
# 7. ABAS DO DASHBOARD
# ==========================================

aba1, aba2, aba3 = st.tabs([
    "📌 Visão geral",
    "🔎 Exploração dos dados",
    "🧪 Simulação de melhorias"
])


# ==========================================
# ABA 1 - VISÃO GERAL
# ==========================================

with aba1:

    st.subheader("Distribuição dos cancelamentos")

    col1, col2 = st.columns(2)

    with col1:

        grafico = px.pie(
            names=["Cancelaram", "Não cancelaram"],
            values=[cancelamentos, ativos],
            hole=0.55,
            title="Proporção de clientes",
            color_discrete_sequence=["#EF4444", "#10B981"],
            template=template
        )

        grafico.update_traces(
            textinfo="percent+label"
        )

        st.plotly_chart(
            grafico,
            use_container_width=True
        )

    with col2:

        resumo = pd.DataFrame({
            "Situação": ["Cancelaram", "Não cancelaram"],
            "Quantidade": [cancelamentos, ativos]
        })

        grafico = px.bar(
            resumo,
            x="Situação",
            y="Quantidade",
            color="Situação",
            title="Quantidade de clientes",
            color_discrete_map={
                "Cancelaram": "#EF4444",
                "Não cancelaram": "#10B981"
            },
            template=template
        )

        st.plotly_chart(
            grafico,
            use_container_width=True
        )

    st.info(
        f"Atualmente, {taxa_cancelamento:.2f}% "
        "dos clientes da base cancelaram seus serviços."
    )


# ==========================================
# ABA 2 - EXPLORAÇÃO DOS DADOS
# ==========================================

with aba2:

    st.subheader("Explore os fatores relacionados ao cancelamento")

    colunas_analise = [
        coluna
        for coluna in tabela.columns
        if coluna not in ["cancelou", "status_cancelamento"]
    ]

    coluna_escolhida = st.selectbox(
        "Selecione uma variável para analisar:",
        colunas_analise
    )

    grafico = px.histogram(
        tabela,
        x=coluna_escolhida,
        color="status_cancelamento",
        barmode="group",
        title=f"Análise de {coluna_escolhida}",
        color_discrete_map={
            "Cancelou": "#EF4444",
            "Não cancelou": "#10B981"
        },
        template=template
    )

    grafico.update_layout(
        xaxis_title=coluna_escolhida,
        yaxis_title="Quantidade de clientes",
        legend_title="Situação"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

    st.subheader("Visualização da base de dados")

    st.dataframe(
        tabela.drop(columns=["status_cancelamento"]),
        use_container_width=True
    )


# ==========================================
# ABA 3 - SIMULAÇÃO DE MELHORIAS
# ==========================================

with aba3:

    st.subheader("Simulação de estratégias de retenção")

    st.markdown(
        """
        Aplique os mesmos critérios utilizados na análise original
        para observar como a composição da base muda.
        """
    )

    st.warning(
        "Esta é uma simulação exploratória, não uma previsão "
        "de clientes que efetivamente deixariam de cancelar."
    )

    simulacao = tabela.copy()

    aplicar_callcenter = st.checkbox(
        "Limitar ligações ao call center a 4 ou menos",
        value=True
    )

    aplicar_atrasos = st.checkbox(
        "Limitar dias de atraso a 20 ou menos",
        value=True
    )

    aplicar_contrato = st.checkbox(
        "Excluir contratos mensais",
        value=True
    )

    if aplicar_callcenter:
        simulacao = simulacao[
            simulacao["ligacoes_callcenter"] <= 4
        ]

    if aplicar_atrasos:
        simulacao = simulacao[
            simulacao["dias_atraso"] <= 20
        ]

    if aplicar_contrato:
        simulacao = simulacao[
            simulacao["duracao_contrato"] != "Monthly"
        ]

    total_simulado = len(simulacao)

    cancelados_simulados = int(
        (simulacao["cancelou"] == 1).sum()
    )

    ativos_simulados = int(
        (simulacao["cancelou"] == 0).sum()
    )

    taxa_simulada = (
        cancelados_simulados / total_simulado * 100
        if total_simulado else 0
    )

    taxa_sem_cancelamento = (
        ativos_simulados / total_simulado * 100
        if total_simulado else 0
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Clientes restantes",
        f"{total_simulado:,}".replace(",", ".")
    )

    col2.metric(
        "Taxa de cancelamento",
        f"{taxa_simulada:.2f}%",
        delta=f"{taxa_simulada - taxa_cancelamento:.2f} p.p.",
        delta_color="inverse"
    )

    col3.metric(
        "Sem cancelamento",
        f"{taxa_sem_cancelamento:.2f}%"
    )

    if total_simulado > 0:

        comparacao = pd.DataFrame({
            "Situação": ["Cancelaram", "Não cancelaram"],
            "Original": [cancelamentos, ativos],
            "Simulação": [
                cancelados_simulados,
                ativos_simulados
            ]
        })

        comparacao_melt = comparacao.melt(
            id_vars="Situação",
            var_name="Base",
            value_name="Quantidade"
        )

        grafico = px.bar(
            comparacao_melt,
            x="Situação",
            y="Quantidade",
            color="Base",
            barmode="group",
            title="Comparação entre a base original e a simulação",
            template=template
        )

        st.plotly_chart(
            grafico,
            use_container_width=True
        )

    else:
        st.warning(
            "Nenhum cliente restou com os filtros selecionados."
        )


# ==========================================
# 8. RODAPÉ
# ==========================================

st.divider()

st.caption(
    "Projeto desenvolvido por Glauco Vinícius Barbosa Telino | "
    "Python • Pandas • Plotly • Streamlit"
)
