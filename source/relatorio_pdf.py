from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm


def gerar_relatorio_pdf(caminho_saida, df_top, df_categoria, df_recorrentes, resumo):
    doc = SimpleDocTemplate(
        str(caminho_saida),
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm,
    )

    styles = getSampleStyleSheet()
    elementos = []

    elementos.append(Paragraph("Relatório Financeiro Mensal", styles["Title"]))
    elementos.append(Spacer(1, 12))

    for titulo, valor in resumo.items():
        elementos.append(Paragraph(f"<b>{titulo}:</b> {valor}", styles["Normal"]))
        elementos.append(Spacer(1, 6))

    # --- Gasto por categoria ---
    elementos.append(Spacer(1, 14))
    elementos.append(Paragraph("Gasto por categoria", styles["Heading2"]))

    tabela_cat = [df_categoria.columns.tolist()] + df_categoria.values.tolist()
    elementos.append(Table(tabela_cat, repeatRows=1))

    # --- Top despesas ---
    elementos.append(Spacer(1, 14))
    elementos.append(Paragraph("Top 10 maiores despesas", styles["Heading2"]))

    tabela_top = [df_top.columns.tolist()] + df_top.values.tolist()
    elementos.append(Table(tabela_top, repeatRows=1))

    # --- Despesas recorrentes ---
    if not df_recorrentes.empty:
        elementos.append(Spacer(1, 14))
        elementos.append(Paragraph("Despesas recorrentes", styles["Heading2"]))

        tabela_rec = [df_recorrentes.columns.tolist()] + df_recorrentes.values.tolist()
        elementos.append(Table(tabela_rec, repeatRows=1))

    doc.build(elementos)

