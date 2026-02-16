import pandas as pd

def gasto_total(df):
    """Gasto total (somente saídas)"""
    return df[df['valor'] < 0]['valor'].sum()   

def gasto_por_mes(df):
    """Gasto total por mês (somente saídas)"""
    return (
        df[df['valor'] < 0]
        .groupby('mes')['valor']
        .sum()
        .abs()
        .reset_index(name="gasto_total")
    )

def gasto_por_categoria(df):
    """Gasto total por categoria"""
    return (
        df[df['valor'] < 0]
        .groupby('categoria')['valor']
        .sum()
        .abs()
        .reset_index(name="gasto_total")
        .sort_values(by='gasto_total', ascending=False)
    )

def gasto_categoria_por_mes(df):
    """Gasto total por categoria ao longo do tempo"""
    return (
        df[df['valor'] < 0]
        .groupby(['mes', 'categoria'])['valor']
        .sum()
        .abs()
        .reset_index(name="gasto_total")
    )

def top_despesas(df, n=10):
    """Maiores despesas individuais"""
    return (
        df[df['valor'] < 0]
        .sort_values('valor')
        .head(n)
        .loc[:, ['data', 'descricao', 'categoria', 'valor']]
    )

def despesas_recorrentes(df, min_meses=3):
    recorrentes = (
        df[df["valor"] < 0]
        .groupby("descricao")["mes"]
        .nunique()
        .reset_index(name="meses")
    )

    return (
        recorrentes[recorrentes["meses"] >= min_meses]
        .sort_values("meses", ascending=False)
    )