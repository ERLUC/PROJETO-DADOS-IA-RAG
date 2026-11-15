from pathlib import Path
from pypdf import PdfReader

# pasta dos documentos
PASTA_DOCUMENTOS = "../documentos"

pdfs = list(Path(PASTA_DOCUMENTOS).glob("*.pdf"))

print(f"PDFs encontrados: {len(pdfs)}")
print()

texto_total = ""

for pdf in pdfs:

    print(f"Lendo: {pdf.name}")

    reader = PdfReader(pdf)

    texto_pdf = ""

    for pagina in reader.pages:

        texto = pagina.extract_text()

        if texto:
            texto_pdf += texto + "\n"

    print(
        f"Caracteres extraídos: {len(texto_pdf)}"
    )

    texto_total += texto_pdf

    print("-" * 50)

print()
print(
    f"Total de caracteres lidos: {len(texto_total)}"
)