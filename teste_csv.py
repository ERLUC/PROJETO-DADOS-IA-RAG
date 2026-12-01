import pandas as pd

df = pd.read_csv(
    r"C:\Users\ei_g_\OneDrive\Área de Trabalho\PROJETO DADOS IA\microdados_censo_da_educacao_superior_2024\microdados_censo_da_educacao_superior_2024\dados\MICRODADOS_CADASTRO_CURSOS_2024.CSV",
    sep=";",
    encoding="latin1",
    low_memory=False
)

print(df.columns.tolist())
print(df.head())