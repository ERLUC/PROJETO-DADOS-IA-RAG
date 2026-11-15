from pathlib import Path
from pypdf import PdfReader

PASTA_DOCUMENTOS = "../documentos"

pdfs = list(
    Path(PASTA_DOCUMENTOS).glob("*.pdf")
)

texto_total = ""

for pdf in pdfs:

    reader = PdfReader(pdf)

    for pagina in reader.pages:

        texto = pagina.extract_text()

        if texto:
            texto_total += texto + "\n"


def criar_chunks(
        texto,
        tamanho=1000,
        sobreposicao=200):

    chunks = []

    inicio = 0

    while inicio < len(texto):

        fim = inicio + tamanho

        chunk = texto[inicio:fim]

        chunks.append(chunk)

        inicio += tamanho - sobreposicao

    return chunks


chunks = criar_chunks(texto_total)

print()

print(
    f"Total de chunks criados: {len(chunks)}"
)

print()

print("Primeiro chunk:")

print("-" * 80)

print(chunks[0][:1000])

print("-" * 80)