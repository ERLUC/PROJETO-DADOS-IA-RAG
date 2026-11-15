from sentence_transformers import SentenceTransformer

print("Carregando modelo...")

modelo = SentenceTransformer(
    'paraphrase-multilingual-MiniLM-L12-v2'
)

texto = "O que é evasão escolar?"

embedding = modelo.encode(texto)

print("Tamanho do embedding:", len(embedding))
print("Primeiros valores:", embedding[:5])