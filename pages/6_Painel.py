import pandas as pd
import streamlit as st

from alimenta import cliente_api, config, urgencia

st.set_page_config(page_title="Painel | Alimenta+", page_icon="📈", layout="wide")
st.title("📈 Painel")
st.write(
    "Este painel mostra o caminho completo dos dados do Alimenta+: o que foi coletado, onde há notícias "
    "de urgência sem organização cadastrada e o resumo feito pelo modelo de linguagem local."
)


# ------------------------------------------------------------ atualizar dados (todos os estados de uma vez)
def coletar_todos_os_estados() -> tuple[int, list[str]]:
    estados = list(config.ESTADOS)
    barra = st.progress(0.0, text="Começando...")
    novas, falhas = 0, []
    for i, uf in enumerate(estados):
        barra.progress(i / len(estados), text=f"Buscando notícias: {config.ESTADOS[uf]} ({i + 1}/{len(estados)})")
        try:
            novas += cliente_api.coletar_noticias(uf)
        except (cliente_api.ApiErro, cliente_api.ApiIndisponivel):
            falhas.append(uf)
    barra.progress(1.0, text="Pronto!")
    return novas, falhas


with st.container(border=True):
    st.markdown("**Atualizar os dados do painel**")
    st.caption(
        "Busca as notícias dos 11 estados de uma vez: as sobre desperdício e doação e as de urgência "
        "(fome, calamidades, emergências)."
    )
    if st.button("🔄 Buscar notícias de todos os estados"):
        novas, falhas = coletar_todos_os_estados()
        st.session_state["aviso_coleta"] = (novas, falhas)
        st.rerun()
    if "aviso_coleta" in st.session_state:
        novas, falhas = st.session_state["aviso_coleta"]
        st.success(f"Coleta concluída: {novas} notícia(s) nova(s).")
        if falhas:
            st.warning("Não foi possível buscar: " + ", ".join(falhas) + ". Tente de novo mais tarde.")

orgs = cliente_api.organizacoes()
pontos = cliente_api.pontos()
noticias = cliente_api.noticias()
noticias_estado = noticias[noticias["UF"].isin(config.ESTADOS)].copy()
noticias_estado["Urgente"] = urgencia.marcar(noticias_estado["Título"])
orgs_estado = orgs[orgs["UF"].isin(config.ESTADOS)]

# ------------------------------------------------------------ 1. caminho dos dados
st.subheader("1. O caminho dos dados")
c1, c2, c3, c4 = st.columns(4)
c1.metric("1. Coleta de notícias", len(noticias_estado), f"{len(orgs)} organizações", delta_color="off")
c2.metric("2. Pontos no mapa", len(pontos))
c3.metric(
    "3. Estados com notícias",
    noticias_estado["UF"].nunique(),
    f"{orgs_estado['UF'].nunique()} com organizações",
    delta_color="off",
)
resumos_todos = cliente_api.resumos()
c4.metric("4. Resumos da IA", len(resumos_todos))
st.caption(
    "Coleta: API do IBGE e feed de notícias, guardados em CSV. Preparação: validação e remoção de repetidos. "
    "Análise: urgência e cobertura por estado. IA: resumo das notícias com um modelo que roda no próprio computador."
)

# ------------------------------------------------------------ 2. os dados
st.subheader("2. Os dados coletados")
col_a, col_b = st.columns(2)
with col_a:
    st.markdown("**Excedente × Doação por estado**")
    por_estado = orgs[orgs["UF"] != config.NACIONAL]
    if por_estado.empty:
        st.info("Sem organizações estaduais.")
    else:
        tabela = por_estado.groupby(["UF", "Tipo"]).size().unstack(fill_value=0)
        try:
            st.bar_chart(tabela, stack=False)  # barras lado a lado
        except TypeError:  # versões antigas do Streamlit não têm o parâmetro stack
            st.bar_chart(tabela)
with col_b:
    st.markdown("**Notícias coletadas por estado**")
    if noticias_estado.empty:
        st.info("Ainda não há notícias com estado. Clique em “Buscar notícias de todos os estados” no topo.")
    else:
        st.bar_chart(noticias_estado.groupby("UF").size())

st.markdown("**Fontes que mais aparecem nas notícias**")
fontes = noticias["Fonte"].replace("", pd.NA).dropna().value_counts().head(8)
if fontes.empty:
    st.info("Sem fontes para mostrar.")
else:
    st.bar_chart(fontes)

# ------------------------------------------------------------ 3. insight + resumo
st.subheader("3. Onde agir primeiro: notícias urgentes e resumo com IA")
st.write(
    "O painel procura, nas manchetes de cada estado, sinais de **urgência alimentar** (enchentes, estiagem, "
    "emergência, “passam fome”, insegurança alimentar...) e cruza com as **organizações cadastradas**. "
    "Estado com notícia urgente e nenhuma organização é onde vale agir primeiro."
)

cobertura = pd.DataFrame({"UF": list(config.ESTADOS)})
cobertura["Estado"] = cobertura["UF"].map(config.ESTADOS)
cobertura["Notícias"] = cobertura["UF"].map(noticias_estado.groupby("UF").size()).fillna(0).astype(int)
cobertura["Urgentes"] = cobertura["UF"].map(noticias_estado.groupby("UF")["Urgente"].sum()).fillna(0).astype(int)
cobertura["Organizações"] = cobertura["UF"].map(orgs_estado.groupby("UF").size()).fillna(0).astype(int)

ALTA = "⚠️ Alta: urgência e nenhuma organização"
ATENCAO = "Atenção: urgência, com organização"
SEM = "Sem sinal de urgência"


def prioridade(linha) -> str:
    if linha["Urgentes"] == 0:
        return SEM
    return ALTA if linha["Organizações"] == 0 else ATENCAO


cobertura["Prioridade"] = cobertura.apply(prioridade, axis=1)
ordem = {ALTA: 0, ATENCAO: 1, SEM: 2}
cobertura = cobertura.assign(_ordem=cobertura["Prioridade"].map(ordem)).sort_values(
    ["_ordem", "Urgentes", "Notícias"], ascending=[True, False, False]
)

if cobertura["Notícias"].sum() == 0:
    st.info("Ainda não há notícias. Clique em “Buscar notícias de todos os estados” no topo da página.")
else:
    prioritarios = cobertura[cobertura["Prioridade"] == ALTA]
    if prioritarios.empty:
        st.success("Nenhum estado tem notícia urgente sem organização cadastrada.")
    else:
        st.warning(
            "Prioridade alta (notícia urgente e **nenhuma organização estadual**): "
            + ", ".join(prioritarios["Estado"])
            + "."
        )
    st.dataframe(
        cobertura[["Estado", "Urgentes", "Notícias", "Organizações", "Prioridade"]],
        hide_index=True,
        use_container_width=True,
    )

    uf = st.selectbox(
        "Veja um estado em detalhe",
        list(cobertura["UF"]),
        format_func=lambda s: f"{s} - {config.ESTADOS[s]}",
        key="painel_uf",
    )
    do_estado = noticias_estado[noticias_estado["UF"] == uf]
    urgentes = do_estado[do_estado["Urgente"]]

    col_n, col_o = st.columns(2)
    with col_n:
        st.markdown(f"**Notícias urgentes em {config.ESTADOS[uf]}**")
        if urgentes.empty:
            st.info("Nenhuma manchete com sinal de urgência. O resumo abaixo usará todas as notícias do estado.")
        else:
            st.dataframe(
                urgentes[["Título", "Fonte", "Data", "Link"]],
                hide_index=True,
                use_container_width=True,
                column_config={"Link": st.column_config.LinkColumn("Link")},
            )
    with col_o:
        st.markdown(f"**Organizações que podem atender {config.ESTADOS[uf]}**")
        orgs_uf = cliente_api.organizacoes(uf=uf)
        if orgs_uf.empty:
            st.warning("Nenhuma organização cadastrada para este estado.")
        else:
            st.dataframe(orgs_uf[["Nome", "Tipo", "UF"]], hide_index=True, use_container_width=True)

    st.markdown("**Resumo com IA**")
    st.caption(
        "O modelo local resume as manchetes urgentes do estado (ou todas, se não houver urgentes). "
        "Na primeira vez o modelo é baixado e pode levar alguns minutos."
    )
    if st.button("✨ Gerar resumo com o modelo local", disabled=do_estado.empty):
        try:
            with st.spinner("Gerando..."):
                resultado = cliente_api.gerar_resumo(uf, "padrao", somente_urgentes=not urgentes.empty)
        except cliente_api.ApiErro as erro:
            st.error(f"Erro {erro.status}: {erro.detalhe}")
        else:
            st.success(resultado["resumo"])
            st.caption(f"{resultado['modelo']} · {resultado['noticias_usadas']} notícias · {resultado['tempo_segundos']} segundos")


with st.expander("Resumos já gerados"):
    historico = cliente_api.resumos(limite=50)
    if historico.empty:
        st.info("Nenhum resumo gerado ainda.")
    else:
        st.dataframe(historico, hide_index=True, use_container_width=True)
        st.download_button("⬇️ Baixar resumos em CSV", historico.to_csv(index=False).encode("utf-8"), "resumos_alimenta_mais.csv", "text/csv")

st.caption("Alimenta+ contribui para o ODS 2 (Fome Zero) e o ODS 12 (Consumo e Produção Responsáveis, meta 12.3).")
