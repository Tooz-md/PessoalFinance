from pathlib import Path
import pandas as pd


def carregar_historico(pasta="data/processado"):
    pasta = Path(pasta)

    arquivos = list(pasta.glob("*.csv"))
    if not arquivos:
        return pd.DataFrame()

    dfs = []
    for arquivo in arquivos:
        df = pd.read_csv(arquivo)
        dfs.append(df)

    historico = pd.concat(dfs, ignore_index=True)
    return historico
