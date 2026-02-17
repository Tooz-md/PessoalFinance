import argparse
from pathlib import Path

from source.extrair_pdf import extrair_dados_pdf
from source.limpar_dados import limpar_dados
from source.categorias import categorizar
from source.metricas import (
    gasto_total,
    gasto_por_mes,
    gasto_por_categoria,
    top_despesas,
    despesas_recorrentes,
)

def main(caminho_pdf):
    caminho_pdf = Path(caminho_pdf)

    if not caminho_pdf.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_pdf}")

    print(f"\nProcessando arquivo: {caminho_pdf.name}\n")

    # Pipeline
    df = extrair_dados_pdf(caminho_pdf)
    df = limpar_dados(df)
    df = categorizar(df, usar_ia=False)

    # Salvar CSV processado
    pasta_saida = Path("data/processado")
    pasta_saida.mkdir(parents=True, exist_ok=True)

    csv_saida = pasta_saida / f"{caminho_pdf.stem}.csv"
    df.to_csv(csv_saida, index=False)

    print("✔ CSV gerado:", csv_saida)

    # Métricas
    print("\nGasto total:")
    print(gasto_total(df))

    print("\nGasto por mês:")
    print(gasto_por_mes(df))

    print("\nGasto por categoria:")
    print(gasto_por_categoria(df))

    print("\nTop 10 maiores despesas:")
    print(top_despesas(df))

    print("\nDespesas recorrentes:")
    print(despesas_recorrentes(df))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Análise financeira pessoal a partir de extrato bancário (PDF)"
    )
    parser.add_argument(
        "--arquivo",
        required=True,
        help="Caminho do arquivo PDF do extrato bancário",
    )

    args = parser.parse_args()
    main(args.arquivo)
