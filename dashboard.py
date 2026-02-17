import streamlit as st
import pandas as pd
from pathlib import Path
import tempfile
import plotly.express as px


from source.extrair_pdf import extrair_dados_pdf
from source.limpar_dados import limpar_dados
from source.categorias import categorizar
#from source.ia_categoria import classificar_em_lote
from source.relatorio_pdf import gerar_relatorio_pdf
from source.historico import carregar_historico
from source.metricas import (
    gasto_total,
    gasto_por_mes,
    gasto_por_categoria,
    top_despesas,
    despesas_recorrentes,
)

st.set_page_config(page_title="Finanças Pessoais", layout="wide")

st.markdown(
    """
    <style>
    h2 {
        margin-top: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📊 Dashboard Financeiro Pessoal")

uploaded_file = st.file_uploader(
    "Faça upload do extrato bancário (PDF)",
    type=["pdf"]
)

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        caminho_pdf = Path(tmp.name)

    df = extrair_dados_pdf(caminho_pdf)
    df = limpar_dados(df)
    df = categorizar(df, usar_ia=False)

    st.success("Extrato processado com sucesso!")

    col1, col2, col3 = st.columns(3)

    col1.metric("💸 Gasto total", f"R$ {abs(gasto_total(df)):.2f}")
    col2.metric("📆 Meses analisados", df['mes'].nunique())
    col3.metric("📄 Lançamentos", len(df))

    st.subheader("📅 Gasto por mês")
    df_mes = gasto_por_mes(df)

    fig_mes = px.line(
        df_mes,
        x="mes",
        y="gasto_total",
        markers=True,
        title="Evolução dos gastos por mês",
    )

    fig_mes.update_layout(
        xaxis_title="Mês",
        yaxis_title="Valor (R$)",
    )
    st.plotly_chart(fig_mes, use_container_width=True)

    st.subheader("🗂️ Gasto por categoria")
    df_cat = gasto_por_categoria(df)

    fig_cat = px.bar(
        df_cat,
        x="categoria",
        y="gasto_total",
        text_auto=".2f",
        title="Gastos por categoria",
    )

    fig_cat.update_layout(
        xaxis_title="Categoria",
        yaxis_title="Valor (R$)",
    )
    st.plotly_chart(fig_cat, use_container_width=True)

    fig_pizza = px.pie(
    df_cat,
    names="categoria",
    values="gasto_total",
    title="Distribuição dos gastos",
)
    st.plotly_chart(fig_pizza, use_container_width=True)

    st.subheader("🔥 Top 10 Maiores Despesas")
    st.dataframe(top_despesas(df))

    st.subheader("🔁 Despesas Recorrentes")
    st.dataframe(despesas_recorrentes(df))

    st.divider()
    st.header("📈 Histórico mensal")

    df_hist = carregar_historico()
    if df_hist.empty:
        st.info("Ainda não há histórico suficiente.")
    else:
        st.write(f"Total de meses no histórico: {df_hist['mes'].nunique()}")

    df_hist_mes = (
        df_hist[df_hist["valor"] < 0]
        .groupby("mes", as_index=False)["valor"]
        .sum()
    )

    df_hist_mes["valor"] = df_hist_mes["valor"].abs()

    fig_hist = px.line(
        df_hist_mes,
        x="mes",
        y="valor",
        markers=True,
        title="Evolução do gasto total ao longo do tempo",
    )
    st.plotly_chart(fig_hist, width="stretch")

    df_hist_cat = (
    df_hist[df_hist["valor"] < 0]
    .groupby(["mes", "categoria"], as_index=False)["valor"]
    .sum()
)

    df_hist_cat["valor"] = df_hist_cat["valor"].abs()

    fig_cat_hist = px.line(
        df_hist_cat,
        x="mes",
        y="valor",
        color="categoria",
        markers=True,
        title="Evolução de gastos por categoria",
    )
    st.plotly_chart(fig_cat_hist, width="stretch")

    st.subheader("📌 Insight rápido")

    ultimo_mes = df_hist_mes.iloc[-1]
    mes_anterior = df_hist_mes.iloc[-2] if len(df_hist_mes) > 1 else None

    if mes_anterior is not None:
        variacao = (
            (ultimo_mes["valor"] - mes_anterior["valor"]) / mes_anterior["valor"]
        ) * 100

        if variacao > 10:
            st.warning(f"⚠️ Seus gastos aumentaram {variacao:.1f}% no último mês.")
        else:
            st.success("✅ Seus gastos estão estáveis.")

    st.subheader("📄 Relatório em PDF")

    if st.button("Gerar relatório PDF"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
            caminho_pdf = Path(tmp_pdf.name)

        resumo = {
            "Gasto total": f"R$ {abs(gasto_total(df)):.2f}",
            "Meses analisados": df['mes'].nunique(),
            "Total de lançamentos": len(df),
        }

        df_top = top_despesas(df)

        gerar_relatorio_pdf(
            caminho_saida=caminho_pdf,
            df_top=top_despesas(df),
            df_categoria=gasto_por_categoria(df),
            df_recorrentes=despesas_recorrentes(df),
            resumo=resumo,
)


        with open(caminho_pdf, "rb") as f:
            st.download_button(
                label="⬇️ Baixar relatório PDF",
                data=f,
                file_name="relatorio_financeiro.pdf",
                mime="application/pdf",
            )
