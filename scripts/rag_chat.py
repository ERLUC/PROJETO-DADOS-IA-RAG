from pathlib import Path
import os

import chromadb

from dotenv import load_dotenv

from sentence_transformers import (
    SentenceTransformer
)

from google import genai


# ====================================================
# Carregar .env
# ====================================================

arquivo_env = (
    Path(__file__).parent.parent / ".env"
)

load_dotenv(arquivo_env)

API_KEY = os.getenv(
    "GOOGLE_API_KEY"
)

if not API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY não encontrada."
    )


import streamlit as st

# ====================================================
# Cache dos recursos
# ====================================================

@st.cache_resource
def carregar_rag():

    print("Conectando ao Gemini...")

    client_gemini = genai.Client(
        api_key=API_KEY
    )

    print("Gemini conectado.")

    print("Carregando embeddings...")

    modelo_embeddings = SentenceTransformer(
        "paraphrase-multilingual-MiniLM-L12-v2"
    )

    print("Embeddings carregados.")

    print("Conectando ao ChromaDB...")

    from pathlib import Path

    CAMINHO_BANCO = (
        Path(__file__).parent.parent / "banco_vetorial"
    )

    print(
        f"Banco vetorial: {CAMINHO_BANCO}"
    )

    client_chroma = chromadb.PersistentClient(
        path=str(CAMINHO_BANCO)
    )

    print("\nCollections encontradas:")

    for c in client_chroma.list_collections():
        print(c.name)

    collection = client_chroma.get_collection(
        name="evasao_escolar"
    )

    print("ChromaDB conectado.")

    return (
        client_gemini,
        modelo_embeddings,
        collection
    )


client_gemini, modelo_embeddings, collection = carregar_rag()


# ====================================================
# Função principal
# ====================================================

def consultar_rag(pergunta):

    embedding = modelo_embeddings.encode(
        pergunta,
        normalize_embeddings=True
    ).tolist()

    resultados = collection.query(
        query_embeddings=[embedding],
        n_results=5
    )

    documentos = resultados[
        "documents"
    ][0]

    metadados = resultados[
        "metadatas"
    ][0]

    contexto = ""

    for doc in documentos:

        contexto += doc
        contexto += "\n\n"

    prompt = f"""
Você é um assistente especialista nos documentos fornecidos.

Responda utilizando APENAS as informações presentes no contexto.

Se a resposta não estiver no contexto,
informe que não encontrou evidências suficientes.

CONTEXTO:

{contexto}

PERGUNTA:

{pergunta}
"""

    resposta = (
        client_gemini.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
    )

    fontes = []

    arquivos_exibidos = set()

    for metadata in metadados:

        arquivo = metadata.get(
            "arquivo",
            "Desconhecido"
        )

        if arquivo not in arquivos_exibidos:

            fontes.append(
                arquivo
            )

            arquivos_exibidos.add(
                arquivo
            )

    return {
        "resposta": resposta.text,
        "fontes": fontes
    }


# ====================================================
# Modo Terminal
# ====================================================

if __name__ == "__main__":

    while True:

        print("\n" + "=" * 80)

        pergunta = input(
            "\nDigite sua pergunta (ou 'sair'): "
        ).strip()

        if pergunta.lower() == "sair":

            print(
                "\nEncerrando sistema..."
            )

            break

        try:

            resultado = consultar_rag(
                pergunta
            )

            print("\n")
            print("=" * 80)
            print("RESPOSTA")
            print("=" * 80)

            print(
                resultado["resposta"]
            )

            print("\n")
            print("=" * 80)
            print("FONTES CONSULTADAS")
            print("=" * 80)

            for fonte in resultado[
                "fontes"
            ]:

                print(
                    f"- {fonte}"
                )

        except Exception as erro:

            print(
                "\nErro durante a consulta:"
            )

            print(erro)