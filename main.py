from source.categorias import categorizar
from source.extrair_pdf import extrair_dados_pdf 
from source.limpar_dados import limpar_dados
from source.metricas import (
    gasto_total,
    gasto_por_mes,
    gasto_por_categoria,
    top_despesas,
    despesas_recorrentes
)

#caso queira usar ia, importar o modulo ia_categorias e a função classificar_com_ia

df = extrair_lancamentos = extrair_dados_pdf('data/bruto/itau_extrato_012026.pdf')
df = limpar_dados(df)
df = categorizar(df)
#df = categorizar(df, usar_ia=True, modelo_ia=classificar_com_ia)
df.to_csv('data/processado/itau_extrato_012026.csv', index=False)

print("Gasto total:")
print(gasto_total(df))

print("\nGasto por mês:")
print(gasto_por_mes(df))

print("\nGasto por categoria:")
print(gasto_por_categoria(df))

print("\nTop 10 maiores despesas:")
print(top_despesas(df))

print("\nDespesas recorrentes:")
print(despesas_recorrentes(df, min_meses=3))