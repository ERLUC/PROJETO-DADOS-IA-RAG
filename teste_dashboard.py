import pandas as pd
import streamlit as st
from scripts.rag_chat import consultar_rag

st.set_page_config(
    page_title="Assistente Inteligente de Dados",
    page_icon="🎓",
    layout="wide"
)
if "favoritos" not in st.session_state:
    st.session_state.favoritos = []

# ==========================================
# LEITURA DOS DADOS
# ==========================================

@st.cache_data
def carregar_dados():

    df = pd.read_csv(
        r"C:\Users\ei_g_\OneDrive\Área de Trabalho\PROJETO DADOS IA\microdados_censo_da_educacao_superior_2024\microdados_censo_da_educacao_superior_2024\dados\MICRODADOS_CADASTRO_CURSOS_2024.CSV",
        sep=";",
        encoding="latin1",
        low_memory=False
    )

    # ==============================================
    # APENAS INSTITUIÇÕES PÚBLICAS
    # TP_REDE = 1 (Pública)
    # ==============================================
    df = df[df["TP_REDE"] == 1]

    colunas_utilizadas = [
        "NO_REGIAO",
        "SG_UF",
        "NO_CURSO",

        "QT_ING",
        "QT_MAT",
        "QT_CONC",

        "QT_SIT_TRANCADA",
        "QT_SIT_DESVINCULADO",
        "QT_SIT_TRANSFERIDO",
        "QT_SIT_FALECIDO",

        "QT_ING_BRANCA",
        "QT_ING_PRETA",
        "QT_ING_PARDA",

        "QT_MAT_BRANCA",
        "QT_MAT_PRETA",
        "QT_MAT_PARDA",

        "QT_CONC_BRANCA",
        "QT_CONC_PRETA",
        "QT_CONC_PARDA",

        "QT_ING_DEFICIENTE",
        "QT_MAT_DEFICIENTE",
        "QT_CONC_DEFICIENTE",

	"QT_ING_FEM",
	"QT_ING_MASC",

	"QT_MAT_FEM",
	"QT_MAT_MASC",

	"QT_CONC_FEM",
	"QT_CONC_MASC"
    ]

    df = df[colunas_utilizadas]

    colunas_numericas = [
        "QT_ING",
        "QT_MAT",
        "QT_CONC",

        "QT_SIT_TRANCADA",
        "QT_SIT_DESVINCULADO",
        "QT_SIT_TRANSFERIDO",
        "QT_SIT_FALECIDO",

        "QT_ING_BRANCA",
        "QT_ING_PRETA",
        "QT_ING_PARDA",

        "QT_MAT_BRANCA",
        "QT_MAT_PRETA",
        "QT_MAT_PARDA",

        "QT_CONC_BRANCA",
        "QT_CONC_PRETA",
        "QT_CONC_PARDA",

        "QT_ING_DEFICIENTE",
        "QT_MAT_DEFICIENTE",
        "QT_CONC_DEFICIENTE",

	"QT_ING_FEM",
	"QT_ING_MASC",

	"QT_MAT_FEM",
	"QT_MAT_MASC",

	"QT_CONC_FEM",
	"QT_CONC_MASC"
    ]

    for col in colunas_numericas:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    return df


df = carregar_dados()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("Filtros")

# ---------------------------
# REGIÃO
# ---------------------------

lista_regioes = sorted(
    df["NO_REGIAO"]
    .dropna()
    .unique()
)

regiao = st.sidebar.selectbox(
    "Região",
    ["Todas"] + list(lista_regioes)
)

# ---------------------------
# UF DEPENDENTE DA REGIÃO
# ---------------------------

df_ufs = df

if regiao != "Todas":

    df_ufs = df_ufs[
        df_ufs["NO_REGIAO"] == regiao
    ]

lista_ufs = sorted(
    df_ufs["SG_UF"]
    .dropna()
    .unique()
)

uf = st.sidebar.selectbox(
    "UF",
    ["Todas"] + list(lista_ufs)
)

# ---------------------------
# CURSOS DEPENDENTES DE
# REGIÃO + UF
# ---------------------------

df_cursos = df

if regiao != "Todas":

    df_cursos = df_cursos[
        df_cursos["NO_REGIAO"] == regiao
    ]

if uf != "Todas":

    df_cursos = df_cursos[
        df_cursos["SG_UF"] == uf
    ]

lista_cursos = sorted(
    df_cursos["NO_CURSO"]
    .dropna()
    .unique()
)

curso = st.sidebar.selectbox(
    "Curso",
    ["Todos"] + list(lista_cursos)
)

st.sidebar.markdown("---")

sexo = st.sidebar.selectbox(
    "Sexo",
    [
        "Total",
        "Feminino",
        "Masculino"
    ]
)

etnia = st.sidebar.selectbox(
    "Etnia",
    [
        "Todas",
        "Branca",
        "Preta",
        "Parda"
    ]
)

st.sidebar.subheader("⭐ Favoritos")
if len(st.session_state.favoritos) == 0:

    st.sidebar.caption(
        "Nenhuma pergunta favoritada."
    )

else:

    for i, favorito in enumerate(
        st.session_state.favoritos
    ):

        col1, col2 = st.sidebar.columns(
            [4, 1]
        )

        with col1:

            st.write(
                favorito
            )

        with col2:

            if st.button(
                "❌",
                key=f"remover_{i}"
            ):

                st.session_state.favoritos.pop(i)

                st.rerun()

# ==========================================
# DATAFRAME FILTRADO
# ==========================================

df_filtrado = df

if regiao != "Todas":

    df_filtrado = df_filtrado[
        df_filtrado["NO_REGIAO"] == regiao
    ]

if uf != "Todas":

    df_filtrado = df_filtrado[
        df_filtrado["SG_UF"] == uf
    ]

if curso != "Todos":

    df_filtrado = df_filtrado[
        df_filtrado["NO_CURSO"] == curso
    ]

# ==========================================
# KPIs
# ==========================================

if sexo == "Feminino":

    ingressantes = df_filtrado["QT_ING_FEM"].fillna(0).sum()
    matriculas = df_filtrado["QT_MAT_FEM"].fillna(0).sum()
    concluintes = df_filtrado["QT_CONC_FEM"].fillna(0).sum()

elif sexo == "Masculino":

    ingressantes = df_filtrado["QT_ING_MASC"].fillna(0).sum()
    matriculas = df_filtrado["QT_MAT_MASC"].fillna(0).sum()
    concluintes = df_filtrado["QT_CONC_MASC"].fillna(0).sum()

else:

    if etnia == "Branca":

        ingressantes = df_filtrado["QT_ING_BRANCA"].fillna(0).sum()
        matriculas = df_filtrado["QT_MAT_BRANCA"].fillna(0).sum()
        concluintes = df_filtrado["QT_CONC_BRANCA"].fillna(0).sum()

    elif etnia == "Preta":

        ingressantes = df_filtrado["QT_ING_PRETA"].fillna(0).sum()
        matriculas = df_filtrado["QT_MAT_PRETA"].fillna(0).sum()
        concluintes = df_filtrado["QT_CONC_PRETA"].fillna(0).sum()

    elif etnia == "Parda":

        ingressantes = df_filtrado["QT_ING_PARDA"].fillna(0).sum()
        matriculas = df_filtrado["QT_MAT_PARDA"].fillna(0).sum()
        concluintes = df_filtrado["QT_CONC_PARDA"].fillna(0).sum()

    elif etnia == "Amarela":

        ingressantes = df_filtrado["QT_ING_AMARELA"].fillna(0).sum()
        matriculas = df_filtrado["QT_MAT_AMARELA"].fillna(0).sum()
        concluintes = df_filtrado["QT_CONC_AMARELA"].fillna(0).sum()

    elif etnia == "Indígena":

        ingressantes = df_filtrado["QT_ING_INDIGENA"].fillna(0).sum()
        matriculas = df_filtrado["QT_MAT_INDIGENA"].fillna(0).sum()
        concluintes = df_filtrado["QT_CONC_INDIGENA"].fillna(0).sum()

    else:

        ingressantes = df_filtrado["QT_ING"].fillna(0).sum()
        matriculas = df_filtrado["QT_MAT"].fillna(0).sum()
        concluintes = df_filtrado["QT_CONC"].fillna(0).sum()

st.divider()

st.subheader("🤖 Assistente Inteligente")

pergunta = st.text_area(
    "Faça uma pergunta sobre o Censo da Educação Superior de 2024",
    height=120,
    placeholder="Ex.: O que é evasão escolar?"
)

if st.button(
    "Consultar Assistente",
    use_container_width=True
):

    if pergunta:

        try:

            with st.spinner(
                "Consultando base vetorial..."
            ):

                resultado = consultar_rag(
                    pergunta
                )

            st.success(
                "Consulta concluída."
            )

            st.markdown(
                "### Resposta"
            )

            st.write(
                resultado["resposta"]
            )

            if st.button(
                "⭐ Salvar pergunta nos favoritos",
                key="salvar_favorito"
            ):

                if pergunta not in st.session_state.favoritos:

                    st.session_state.favoritos.append(
                        pergunta
                    )

                    st.success(
                        "Pergunta adicionada aos favoritos."
                    )

                else:

                    st.info(
                        "Essa pergunta já está nos favoritos."
                    )

            st.markdown(
                "### Fontes Consultadas"
            )

            for fonte in resultado["fontes"]:

                st.write(
                    f"📄 {fonte}"
                )

        except Exception as erro:

            st.error(
                f"Erro: {erro}"
            )

    else:

        st.warning(
            "Digite uma pergunta antes de consultar."
        )


if sexo == "Total" and etnia == "Todas":

    evasao = float(
        df_filtrado[
            [
                "QT_SIT_TRANCADA",
                "QT_SIT_DESVINCULADO",
                "QT_SIT_TRANSFERIDO",
                "QT_SIT_FALECIDO"
            ]
        ]
        .fillna(0)
        .to_numpy()
        .sum()
    )

    evasao_kpi = f"{int(evasao):,}".replace(",", ".")

else:

    evasao_kpi = "N/D"

ing_parda = (
    df_filtrado["QT_ING_PARDA"]
    .fillna(0)
    .sum()
)

ing_preta = (
    df_filtrado["QT_ING_PRETA"]
    .fillna(0)
    .sum()
)

ing_branca = (
    df_filtrado["QT_ING_BRANCA"]
    .fillna(0)
    .sum()
)

ing_pcd = (
    df_filtrado["QT_ING_DEFICIENTE"]
    .fillna(0)
    .sum()
)

# ==========================================
# DASHBOARD
# ==========================================

st.title(
    "Indicadores do Censo da Educação Superior"
)

st.caption(
    "Sistema de consulta ao Censo da Educação Superior 2024"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Ingressantes",
    f"{int(ingressantes):,}".replace(",", ".")
)

col2.metric(
    "Matrículas",
    f"{int(matriculas):,}".replace(",", ".")
)

col3.metric(
    "Concluintes",
    f"{int(concluintes):,}".replace(",", ".")
)

col4.metric(
    "Evasão",
    evasao_kpi
)

#ETNIA
st.divider()

st.subheader("👥 Distribuição dos Ingressantes por Etnia")

df_etnia = pd.DataFrame(
    {
        "Etnia": [
            "Branca",
            "Preta",
            "Parda"
        ],
        "Quantidade": [
            df_filtrado["QT_ING_BRANCA"].sum(),
            df_filtrado["QT_ING_PRETA"].sum(),
            df_filtrado["QT_ING_PARDA"].sum()
        ]
    }
)

st.bar_chart(
    df_etnia.set_index("Etnia")
)

#MATRICULA POR ESTADO
st.divider()

st.subheader("🗺️ Matrículas por Estado")

ufs = (
    df_filtrado
    .groupby("SG_UF")["QT_MAT"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(ufs)


#POR GENERO
st.divider()

st.subheader("🚻 Distribuição por Sexo")

df_sexo = pd.DataFrame(
    {
        "Sexo": [
            "Feminino",
            "Masculino"
        ],
        "Quantidade": [
            df_filtrado["QT_MAT_FEM"].sum(),
            df_filtrado["QT_MAT_MASC"].sum()
        ]
    }
)

st.bar_chart(
    df_sexo.set_index("Sexo")
)



