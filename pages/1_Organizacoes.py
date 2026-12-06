import pandas as pd
import streamlit as st

from alimenta import cliente_api, config

st.set_page_config(page_title="Organizações | Alimenta+", page_icon="🤝", layout="wide")
st.title("🤝 Organizações e pontos de doação")

if "aviso" in st.session_state:
    st.success(st.session_state.pop("aviso"))

aba_buscar, aba_cadastrar = st.tabs(["🔎 Encontrar", "➕ Cadastrar"])

# ----------------------------------------------------------------- encontrar: mapa + lista
with aba_buscar:
    col_uf, col_tipo = st.columns(2)
    uf = col_uf.selectbox("Estado", ["Todos"] + sorted(config.ESTADOS))
    tipos = col_tipo.multiselect("Mostrar", config.TIPOS, default=config.TIPOS)
    uf_filtro = None if uf == "Todos" else uf

    st.subheader("No mapa")
    pontos = cliente_api.pontos(uf=uf_filtro, tipos=tipos)
    if pontos.empty:
        st.info("Nenhum ponto encontrado para esse filtro.")
    else:
        cores = {"Excedente": "#E4572E", "Doação": "#2E9E5B"}
        st.map(pontos.assign(cor=pontos["Tipo"].map(cores)), latitude="lat", longitude="lon", color="cor", size=20000)
        st.caption("🟠 Excedente   🟢 Doação   ·   as posições são aproximadas (capital de cada estado).")

    st.subheader("Em lista")
    base = cliente_api.organizacoes()
    resultado = cliente_api.organizacoes(uf=uf_filtro, tipos=tipos)
    if resultado.empty:
        st.info("Nenhuma organização encontrada.")
    else:
        st.dataframe(
            resultado,
            hide_index=True,
            use_container_width=True,
            column_config={"Site": st.column_config.LinkColumn("Site")},
        )
    st.caption(f"{len(resultado)} organização(ões) exibida(s) de {len(base)} na base.")
    st.download_button(
        "⬇️ Baixar base completa em CSV",
        base.to_csv(index=False).encode("utf-8"),
        "organizacoes_alimenta_mais.csv",
        "text/csv",
    )

# ----------------------------------------------------------------- cadastrar
with aba_cadastrar:
    st.subheader("Adicionar uma organização")
    with st.form("nova_organizacao", clear_on_submit=True):
        nome = st.text_input("Nome")
        tipo = st.selectbox("Tipo", config.TIPOS)
        estado = st.selectbox("Estado", [config.NACIONAL] + sorted(config.ESTADOS))
        ajuda = st.text_input("Como ajudar")
        site = st.text_input("Site")
        enviar = st.form_submit_button("Adicionar")
    if enviar:
        try:
            cliente_api.criar_organizacao(nome, tipo, estado, ajuda, site)
        except cliente_api.ApiErro as erro:
            st.error(erro.detalhe)
        else:
            st.session_state["aviso"] = f"'{nome.strip()}' foi adicionada e salva na base."
            st.rerun()

    st.subheader("Ou importar várias de uma vez")
    st.write("O CSV precisa ter as colunas **Nome**, **Tipo** e **UF** (e, se quiser, *Como ajudar* e *Site*).")
    arquivo = st.file_uploader("Escolha um arquivo CSV", type="csv")
    if arquivo and st.button("Importar"):
        try:
            novas = pd.read_csv(arquivo, dtype=str, encoding="utf-8-sig")
            adicionadas, ignoradas = cliente_api.importar_organizacoes(novas)
        except (ValueError, pd.errors.ParserError, UnicodeDecodeError) as erro:
            st.error(f"Não foi possível importar: {erro}")
        else:
            st.session_state["aviso"] = (
                f"{adicionadas} organização(ões) importada(s); {ignoradas} ignorada(s) (inválidas ou repetidas)."
            )
            st.rerun()
