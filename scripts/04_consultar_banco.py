import chromadb

from sentence_transformers import SentenceTransformer


# ====================================================
# Modelo de embeddings
# ====================================================

print("=" * 60)
print("Carregando modelo...")
print("=" * 60)

modelo = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

print("Modelo carregado com sucesso.")


# ====================================================
# Banco vetorial
# ====================================================

client = chromadb.PersistentClient(
    path="../banco_vetorial"
)

collection = client.get_collection(
    name="evasao_escolar"
)

print("Banco vetorial conectado.")


# ====================================================
# Consulta
# ====================================================

while True:

    pergunta = input(
        "\nDigite sua pergunta (ou 'sair'): "
    ).strip()

    if pergunta.lower() == "sair":
        print("\nEncerrando consulta...")
        break

    print("\nBuscando...")

    embedding = modelo.encode(
        pergunta,
        normalize_embeddings=True
    ).tolist()

    resultados = collection.query(
        query_embeddings=[embedding],
        n_results=5
    )

    documentos = resultados["documents"][0]
    metadados = resultados["metadatas"][0]
    distancias = resultados["distances"][0]

    print("\n" + "=" * 80)
    print("RESULTADOS ENCONTRADOS")
    print("=" * 80)

    for i, (
        documento,
        metadata,
        distancia
    ) in enumerate(
        zip(
            documentos,
            metadados,
            distancias
        ),
        start=1
    ):

        print(f"\nRESULTADO #{i}")

        print(
            f"Arquivo : {metadata.get('arquivo')}"
        )

        print(
            f"Chunk    : {metadata.get('chunk')}"
        )

        print(
            f"Fonte    : {metadata.get('fonte')}"
        )

        print(
            f"Distância: {distancia:.4f}"
        )

        print("\nTRECHO RECUPERADO:")
        print("-" * 80)

        print(documento)

        print("-" * 80)

    print("\nConsulta finalizada.")