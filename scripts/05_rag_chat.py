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

    print(
        "Erro: GOOGLE_API_KEY não encontrada."
    )

    exit()


# ====================================================
# Gemini
# ====================================================

print("Conectando ao Gemini...")

client_gemini = genai.Client(
    api_key=API_KEY
)

print("Gemini conectado.")


# ====================================================
# Modelo de Embeddings
# ====================================================

print("Carregando modelo de embeddings...")

modelo_embeddings = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

print("Modelo carregado.")


# ====================================================
# Banco vetorial
# ====================================================

print("Conectando ao ChromaDB...")

client_chroma = chromadb.PersistentClient(
    path="../banco_vetorial"
)

collection = client_chroma.get_collection(
    name="evasao_escolar"
)

print("Banco vetorial conectado.")


# ====================================================
# Loop principal
# ====================================================

while True:

    print("\n" + "=" * 80)

    pergunta = input(
        "\nDigite sua pergunta (ou 'sair'): "
    ).strip()

    if pergunta.lower() == "sair":

        print("\nEncerrando sistema...")
        break

    try:

        # ============================================
        # Embedding da pergunta
        # ============================================

        embedding = modelo_embeddings.encode(
            pergunta,
            normalize_embeddings=True
        ).tolist()

        # ============================================
        # Busca vetorial
        # ============================================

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

        # ============================================
        # Contexto
        # ============================================

        contexto = ""

        for doc in documentos:

            contexto += doc
            contexto += "\n\n"

        # ============================================
        # Prompt RAG
        # ============================================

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

        print(
            "\nConsultando Gemini..."
        )

        # ============================================
        # Gemini
        # ============================================

        resposta = (
            client_gemini.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )
        )

        print("\n")
        print("=" * 80)
        print("RESPOSTA")
        print("=" * 80)

        print(
            resposta.text
        )

        # ============================================
        # Fontes utilizadas
        # ============================================

        print("\n")
        print("=" * 80)
        print("FONTES CONSULTADAS")
        print("=" * 80)

        arquivos_exibidos = set()

        for metadata in metadados:

            arquivo = metadata.get(
                "arquivo",
                "Desconhecido"
            )

            if arquivo not in arquivos_exibidos:

                print(f"- {arquivo}")

                fonte = metadata.get(
                    "fonte",
                    ""
                )

                if fonte:
                    print(
                        f"  {fonte}"
                    )

                arquivos_exibidos.add(
                    arquivo
                )

    except Exception as erro:

        print("\nErro durante a consulta:")
        print(erro)