import pandas as pd

def limpar_dados(df):
    # Padroniza nomes de colunas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("ç", "c")
        .str.replace("ã", "a")
        .str.replace("á", "a")
        .str.replace("é", "e")
        .str.replace("í", "i")
        .str.replace("ó", "o")
        .str.replace("ú", "u")
    )

    # Data
    df["data"] = pd.to_datetime(df["data"], dayfirst=True, errors="coerce")

    # Valor (garante float)
    df["valor"] = (
        df["valor"]
        .astype(str)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
        .astype(float)
    )

    # 🔥 COLUNA CHAVE PARA ANÁLISE TEMPORAL
    df["mes"] = df["data"].dt.to_period("M").astype(str)

    return df
