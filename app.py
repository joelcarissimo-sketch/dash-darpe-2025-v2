import streamlit as st
import pandas as pd
import plotly.express as px



# ------------------------------
# Carregar os dados
# ------------------------------
participantes = pd.read_csv("Participantes.csv")
ministerios = pd.read_csv("Ministerio.csv")
cidades = pd.read_csv("Cidades.csv")
cidade_ministerio = pd.read_csv("Cidadeministerio.csv")

# ------------------------------
# Configuração da página
# ------------------------------
st.set_page_config(page_title="Dashboard DARPE 2025", layout="wide")

st.title("📊 Dashboard DARPE 2025 – Regional Sorocaba")

# ------------------------------
# Menu lateral
# ------------------------------
st.sidebar.title("📌 Menu do Dashboard")
opcao = st.sidebar.radio(
    "Escolha uma visualização:",
    [
        "Resumo Geral",
        "Distribuição por Sexo",
        "Distribuição por Ministério",
        "Participação Percentual dos Ministérios",
        "Top 5 Cidades",
        "Participantes por Cidade e Ministério"
    ]
)

# ------------------------------
# Opção 1 – Resumo Geral
# ------------------------------
if opcao == "Resumo Geral":
    total_participantes = participantes["totalparticipantes"].sum()
    total_cidades = cidades["Cidade"].nunique()
    total_ministerios = ministerios["Ministerio"].nunique()

    st.subheader("📌 Resumo Geral")
    col1, col2, col3 = st.columns(3)

    col1.metric("Total de Participantes", total_participantes)
    col2.metric("Total de Cidades", total_cidades)
    col3.metric("Total de Ministérios", total_ministerios)

# ------------------------------
# Opção 2 – Distribuição por Sexo
# ------------------------------
elif opcao == "Distribuição por Sexo":
    st.subheader("👥 Distribuição por Participante")
    fig = px.pie(
        participantes,
        names="sexo",
        values="totalparticipantes",
        title="Distribuição por Participante",
        # color="sexo",  # define as cores com base na categoria
        # color_discrete_map={
        #    "Irmão": "#1f77b4",  # azul
        #    "Irmã": "#e75480"    # rosa/pink
        #}
    )
    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Opção 3 – Distribuição por Ministério
# ------------------------------
elif opcao == "Distribuição por Ministério":
    st.subheader("🎼 Distribuição por Ministério")
    fig = px.bar(
        ministerios,
        x="Total",
        y="Ministerio",
        orientation="h",
        title="Distribuição por Ministério",
        text="Total"
    )
    fig.update_traces(textposition="outside", marker_color="#1f77b4")
    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Opção 4 – Participação Percentual dos Ministérios
# ------------------------------
elif opcao == "Participação Percentual dos Ministérios":
    st.subheader("📊 Participação Percentual dos Ministérios")
    fig = px.pie(
        ministerios,
        names="Ministerio",   # <-- corrigido (sem acento)
        values="Total",
        title="Participação Percentual dos Ministérios"
    )
    st.plotly_chart(fig, use_container_width=True)


# ------------------------------
# Opção 5 – Top 5 Cidades
# ------------------------------
elif opcao == "Top 5 Cidades":
    st.subheader("🏙️ Top 5 Cidades com mais Participantes")
    top5 = cidades.sort_values(by="Total de Participantes", ascending=False).head(5)
    fig = px.bar(
        top5,
        x="Cidade",
        y="Total de Participantes",
        title="Top 5 Cidades",
        text="Total de Participantes"
    )
    fig.update_traces(textposition="outside", marker_color="#0a3d62")
    st.plotly_chart(fig, use_container_width=True)

# ------------------------------
# Opção 6 – Participantes por Cidade e Ministério
# ------------------------------
elif opcao == "Participantes por Cidade e Ministério":
    st.subheader("🌍 Participantes por Cidade e Ministério")
    fig = px.treemap(
        cidade_ministerio,
        path=["Cidade", "Ministerio"],
        values="Total",
        title="Participantes por Cidade e Ministério"
    )
    st.plotly_chart(fig, use_container_width=True)
