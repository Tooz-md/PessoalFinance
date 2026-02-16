import google.generativeai as genai

genai.configure(api_key="AIzaSyDvo3pITuzkmH5WQ5jM53RzlOZ9Q9vYjGw")

model = genai.GenerativeModel("models/gemini-2.0-pro")

def classificar_com_ia(descricao: str) -> str:
    prompt = f"""
Classifique a transação financeira abaixo em UMA categoria curta.
Use categorias como:
Alimentação, Transporte, Cartão de Crédito, Internet,
Telefonia, Assinaturas, Transferências, Rendimentos, Outros.

Transação: "{descricao}"

Responda apenas com o nome da categoria.
"""
    response = model.generate_content(prompt)
    return response.text.strip()