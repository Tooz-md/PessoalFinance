import matplotlib.pyplot as plt

def grafico_gasto_por_mes(df_gasto_mes):
    plt.figure(figsize=(8, 5))
    plt.bar(df_gasto_mes['mes'], df_gasto_mes['gasto_total'])
    plt.title('Gasto Total por Mês')
    plt.xlabel('Mês')
    plt.ylabel('Valor gasto (R$)')
    plt.tight_layout()
    plt.show()  

def grafico_gasto_por_categoria(df_gasto_categoria):
    plt.figure(figsize=(8, 5))
    plt.barh(
        df_gasto_categoria['categoria'], 
        df_gasto_categoria['gasto_total'], 
    )
plt.title('Gasto Total por Categoria')
plt.xlabel('Valor gasto (R$)')  
plt.ylabel('Categoria')
plt.tight_layout()
plt.show()