def categorizar_regra(descricao: str) -> str | None:
    d = descricao.lower()

    # Transferências / PIX
    if "pix" in d:
        return "Transferências"

    # Cartão de crédito
    if "fatura paga cartao" in d:
        return "Cartão de Crédito"

    # Telecom / Internet
    if "claro" in d:
        return "Telefonia"
    if "nio fibra" in d:
        return "Internet"

    # Assinaturas / Serviços
    if "grupoq" in d or "pushinpay" in d:
        return "Assinaturas"

    # Posto / combustível
    if "posto" in d:
        return "Combustível"

    # Rendimentos
    if "rend pago" in d:
        return "Rendimentos"

    return None

def categorizar(df, usar_ia=False, modelo_ia=None):
    # 1️⃣ regra
    df["categoria"] = df["descricao"].apply(categorizar_regra)

    # 2️⃣ IA (só no que sobrar)
    if usar_ia and modelo_ia:
        pendentes = df[df["categoria"].isna()]

        if not pendentes.empty:
            categorias_ia = []
            for desc in pendentes["descricao"]:
                categorias_ia.append(modelo_ia(desc))

            df.loc[pendentes.index, "categoria"] = categorias_ia

    # 3️⃣ fallback final
    df["categoria"] = df["categoria"].fillna("Outros")

    return df

    if usar_ia and modelo_ia:
        try:
            categorias_ia = modelo_ia(df["descricao"].tolist())
            df["categoria"] = categorias_ia
        except Exception:
            df["categoria"] = "Outros"
