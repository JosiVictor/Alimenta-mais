"""Alimenta+ — página inicial."""
import streamlit as st

st.set_page_config(page_title="Início | Alimenta+", page_icon="🍽️", layout="wide")

st.title("🍽️ Alimenta+")
st.subheader("Alimento que sobra não deveria virar lixo, deveria chegar a quem precisa")
st.write(
    "Todos os dias, alimentos bons para o consumo são jogados fora, enquanto muitas famílias não "
    "têm comida suficiente. O alimento existe, mas falta informação para ele chegar a quem precisa. "
    "O **Alimenta+** reúne organizações de doação, centrais de excedente e notícias de cada estado "
    "para mostrar **onde há urgência e faltam organizações**, e assim ajudar o alimento a chegar "
    "antes de se perder."
)

st.divider()
st.subheader("Objetivos de Desenvolvimento Sustentável")
c1, c2, c3 = st.columns(3)
ALTURA = 300 
with c1.container(border=True, height=ALTURA):
    st.markdown("### ODS 2")
    st.markdown("**Fome Zero**")
    st.write("Meta 2.1: acabar com a fome e garantir que todas as pessoas, principalmente as mais pobres e vulneráveis, tenham comida segura, nutritiva e suficiente o ano todo.")
with c2.container(border=True, height=ALTURA):
    st.markdown("### ODS 12")
    st.markdown("**Consumo e Produção Responsáveis**")
    st.write("Meta 12.3: reduzir pela metade o desperdício de alimentos por pessoa (no varejo e em casa) e diminuir as perdas na produção e no transporte, inclusive as pós-colheita.")
with c3.container(border=True, height=ALTURA):
    st.markdown("### ODS 17")
    st.markdown("**Parcerias e Meios de Implementação**")
    st.write("Reúne dados para ONGs, empresas e poder público atuarem juntos.")

st.divider()
st.subheader("O que você encontra aqui")
st.page_link("pages/1_Organizacoes.py", label="Organizações e pontos de doação, no mapa e em lista, e cadastro de novas", icon="🤝")
st.page_link("pages/6_Painel.py", label="Painel: onde há urgência e falta organização, com resumo feito por IA", icon="📈")

st.caption("Alimenta+ · ODS 2, ODS 12 e ODS 17")
