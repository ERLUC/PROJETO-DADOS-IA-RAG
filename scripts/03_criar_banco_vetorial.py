from pathlib import Path
from pypdf import PdfReader

import chromadb
from sentence_transformers import SentenceTransformer


# ====================================================
# Criar chunks
# ====================================================

def criar_chunks(
    texto,
    tamanho=1000,
    sobreposicao=200
):
    chunks = []

    inicio = 0

    while inicio < len(texto):
        fim = inicio + tamanho

        chunk = texto[inicio:fim].strip()

        if chunk:
            chunks.append(chunk)

        inicio += tamanho - sobreposicao

    return chunks


# ====================================================
# Modelo de embeddings
# ====================================================

print("=" * 60)
print("Carregando modelo de embeddings...")
print("=" * 60)

modelo = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

print("Modelo carregado com sucesso.")


# ====================================================
# Banco vetorial
# ====================================================

print("\nConectando ao banco vetorial...")

client = chromadb.PersistentClient(
    path="../banco_vetorial"
)

# Remove coleção antiga
try:
    client.delete_collection(
        name="evasao_escolar"
    )
    print("Coleção antiga removida.")
except Exception:
    print("Nenhuma coleção anterior encontrada.")

# Cria nova coleção
collection = client.create_collection(
    name="evasao_escolar"
)

print("Nova coleção criada.")


# ====================================================
# PDFs
# ====================================================

PASTA_DOCUMENTOS = "../documentos"

pdfs = sorted(
    Path(PASTA_DOCUMENTOS).glob("*.pdf")
)

print(f"\nPDFs encontrados: {len(pdfs)}")

contador_chunks = 0
contador_arquivos = 0

for pdf in pdfs:

    try:

        print("\n" + "=" * 60)
        print(f"Processando: {pdf.name}")
        print("=" * 60)

        reader = PdfReader(pdf)

        texto_pdf = ""

        for pagina in reader.pages:

            texto = pagina.extract_text()

            if texto:
                texto_pdf += texto + "\n"

        # ====================================================
        # Limpeza básica do texto
        # ====================================================

        texto_pdf = texto_pdf.replace("\r", " ")
        texto_pdf = texto_pdf.replace("\t", " ")

        while "\n\n" in texto_pdf:
            texto_pdf = texto_pdf.replace(
                "\n\n",
                "\n"
            )

        texto_pdf = " ".join(
            texto_pdf.split()
        )

        # ====================================================
        # Chunking
        # ====================================================

        chunks = criar_chunks(
            texto_pdf,
            tamanho=1000,
            sobreposicao=200
        )

        print(f"Chunks gerados: {len(chunks)}")

        # ====================================================
        # Embeddings + gravação
        # ====================================================

        for i, chunk in enumerate(chunks):

            embedding = modelo.encode(
                chunk,
                normalize_embeddings=True
            ).tolist()

            collection.add(
                ids=[
                    f"{pdf.stem}_{i}"
                ],
                documents=[
                    chunk
                ],
                embeddings=[
                    embedding
                ],
                metadatas=[
                    {
                        "arquivo": pdf.name,
                        "chunk": i,
			"fonte": str(pdf.resolve()),
			"total_paginas": len(reader.pages)
                    }
                ]
            )

            contador_chunks += 1

        contador_arquivos += 1

        print(
            f"✓ {pdf.name} processado com sucesso."
        )

    except Exception as erro:

        print(
            f"Erro ao processar {pdf.name}: {erro}"
        )

        continue


# ====================================================
# Resumo final
# ====================================================

print("\n" + "=" * 60)
print("BANCO VETORIAL CRIADO COM SUCESSO")
print("=" * 60)

print(
    f"Arquivos processados: {contador_arquivos}"
)

print(
    f"Chunks gravados: {contador_chunks}"
)

print(
    "Coleção: evasao_escolar"
)

print(
    "Pasta do banco: ../banco_vetorial"
)