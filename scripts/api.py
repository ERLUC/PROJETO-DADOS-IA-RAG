from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import os

import chromadb

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai

from fastapi import FastAPI
from pydantic import BaseModel

# ====================================================
# API
# ====================================================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Pergunta(BaseModel):
    texto: str


# ====================================================
# Carregar .env
# ====================================================

arquivo_env = Path(__file__).parent.parent / ".env"

load_dotenv(arquivo_env)

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise Exception("GOOGLE_API_KEY não encontrada.")


# ====================================================
# Gemini
# ====================================================

client_gemini = genai.Client(
    api_key=API_KEY
)

# ====================================================
# Embeddings
# ====================================================

modelo_embeddings = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# ====================================================
# Banco Vetorial
# ====================================================

client_chroma = chromadb.PersistentClient(
    path="../banco_vetorial"
)

collection = client_chroma.get_collection(
    name="evasao_escolar"
)

# ====================================================
# Rota inicial
# ====================================================

@app.get("/")
def inicio():

    return {
        "status": "RAG funcionando"
    }


# ====================================================
# Chat
# ====================================================

@app.post("/chat")
def chat(pergunta: Pergunta):

    embedding = modelo_embeddings.encode(
        pergunta.texto,
        normalize_embeddings=True
    ).tolist()

    resultados = collection.query(
        query_embeddings=[embedding],
        n_results=5
    )

    documentos = resultados["documents"][0]

    metadados = resultados["metadatas"][0]

    fontes = []

    for metadata in metadados:
        arquivo = metadata.get("arquivo")

        if arquivo and arquivo not in fontes:
            fontes.append(arquivo)

    contexto = ""

    for doc in documentos:
        contexto += doc + "\n\n"

    prompt = f"""
Você é um assistente especialista nos documentos fornecidos.

Responda utilizando APENAS as informações presentes no contexto.

Se a resposta não estiver no contexto,
informe que não encontrou evidências suficientes.

CONTEXTO:

{contexto}

PERGUNTA:

{pergunta.texto}
"""

    resposta = client_gemini.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return {
        "resposta": resposta.text,
        "fontes": fontes
    }