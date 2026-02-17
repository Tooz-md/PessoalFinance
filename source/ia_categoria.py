import os
from dotenv import load_dotenv
import google.generativeai as genai
from functools import lru_cache

# =========================================================
# Carrega variáveis de ambiente (.env)
# =========================================================
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY não encontrada. "
        "Defina a variável de ambiente ou crie um arquivo .env."
    )

genai.configure(api_key=API_KEY)

# Modelo recomendado para classificação
model = genai.GenerativeModel("gemini-1.5-flash")

# =========================================================
# Classificação INDIVIDUAL (uso pontual / testes)
# =========================================================
@lru_cache(maxsize=500)
def classificar_com_ia(descricao: str) -> str:
    """
    Classifica uma única descrição financeira usando IA.
    Retorna uma categoria curta.
    """

    prompt = f"""
Classifique a transação financeira abaixo em UMA categoria curta.

Categorias possíveis:
- Alimentação
- Transporte
- Cartão de Crédito
- Internet
- Telefonia
- Assinaturas
- Transferências
- Moradia
- Lazer
- Rendimentos
- Outros

Transação:
"{descricao}"

Responda apenas com o nome da categoria.
"""

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception:
        return "Outros"


# =========================================================
# Classificação EM LOTE (recomendada para PDFs grandes)
# =========================================================
def classificar_em_lote(descricoes: list[str]) -> list[str]:
    """
    Classifica uma lista de descrições financeiras em lote.
    Retorna uma lista de categorias na MESMA ordem.
    """

    if not descricoes:
        return []

    # proteção contra prompt gigante
    descricoes = descricoes[:150]

    prompt = """
Você é um classificador financeiro.
Classifique cada descrição abaixo em UMA categoria curta.

Categorias possíveis:
- Alimentação
- Transporte
- Cartão de Crédito
- Internet
- Telefonia
- Assinaturas
- Transferências
- Moradia
- Lazer
- Rendimentos
- Outros

Retorne exatamente UMA categoria por linha,
na MESMA ORDEM das descrições.
    
Descrições:
""" + "\n".join(descricoes)

    try:
        response = model.generate_content(prompt)

        categorias = [
            linha.strip()
            for linha in response.text.splitlines()
            if linha.strip()
        ]

        # fallback de segurança
        if len(categorias) != len(descricoes):
            return ["Outros"] * len(descricoes)

        return categorias

    except Exception:
        return ["Outros"] * len(descricoes)
