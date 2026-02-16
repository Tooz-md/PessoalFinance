import pdfplumber
import pandas as pd
import re   

#Extrair os dados do PDF e armazenar em uma lista de linhas
def extrair_dados_pdf(caminho_pdf):
    linhas = []

    with pdfplumber.open(caminho_pdf) as pdf:
        for page in pdf.pages:
            texto = page.extract_text()
            for linha in texto.split('\n'):
                linhas.append(linha.strip())
    ppadrao = re.compile(
        r'(?P<data>\d{2}/\d{2}/\d{4})\s+'
        r'(?P<descricao>.+?)\s+'
        r'(?P<valor>-?\d{1,3}(?:\.\d{3})*,\d{2})$'
    )

    registros = []
    for linha in linhas:
        if "SALDO DO DIA" in linha:
            continue
        match = ppadrao.search(linha)
        if match:
            registros.append(match.groupdict())
    
    return pd.DataFrame(registros)