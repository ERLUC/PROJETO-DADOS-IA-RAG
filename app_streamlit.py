import streamlit as st

st.set_page_config(
    page_title="Assistente Inteligente de Dados",
    page_icon="🎓",
    layout="wide"
)

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

with st.sidebar:

    st.title("Indicadores")

    st.image("imagens/evasao.png")

    st.image("imagens/geral.png")

    st.image("imagens/turno.png")


# ------------------------------------------------
# TÍTULO
# ------------------------------------------------

st.title(
    "Assistente Inteligente de Dados"
)

st.markdown(
    """
Sistema baseado em RAG para consulta ao
Censo da Educação Superior.
"""
)

# ------------------------------------------------
# KPIs
# ------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Ingressantes",
        "5,0 Mi"
    )

with col2:
    st.metric(
        "Concluintes",
        "1,4 Mi"
    )

with col3:
    st.metric(
        "Taxa de Evasão",
        "28%"
    )

# ------------------------------------------------
# ÁREA DO CHAT
# ------------------------------------------------

st.divider()

pergunta = st.chat_input(
    "Digite sua pergunta..."
)

if pergunta:

    st.chat_message(
        "user"
    ).write(
        pergunta
    )

    st.chat_message(
        "assistant"
    ).write(
        "Aqui entra a resposta do RAG."
    )