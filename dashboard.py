# ============================================================
#  dashboard.py  —  Dashboard interativo completo
#  Execute com:  streamlit run dashboard.py
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium
from folium.plugins import HeatMap
import numpy as np

st.set_page_config(
    page_title="Acidentes Fortaleza",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
  [data-testid="stAppViewContainer"] { background:#0d1117; }
  [data-testid="stSidebar"]          { background:#161b22; border-right:1px solid #30363d; }
  h1,h2,h3 { color:#FF6B35 !important; }
  .kpi-card {
    background:#161b22; border-radius:14px;
    padding:20px 24px; border-left:4px solid #FF6B35;
    margin-bottom:8px;
  }
  .kpi-val   { font-size:2.1rem; font-weight:800; color:#FF6B35; }
  .kpi-label { font-size:0.82rem; color:#8b949e; margin-top:2px; }
  .kpi-card2 { border-left-color:#4D9DE0; }
  .kpi-card3 { border-left-color:#3BB273; }
  .kpi-card4 { border-left-color:#EF476F; }
  .kpi-card5 { border-left-color:#FFD166; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def carregar():
    df = pd.read_csv("acidentes_fortaleza.csv")
    df["data"] = pd.to_datetime(df["data"])
    return df

df_full = carregar()

# ── Sidebar ────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🚦 Filtros")
    st.markdown("---")

    anos = sorted(df_full["ano"].unique())
    anos_sel = st.multiselect("📅 Ano", anos, default=anos)

    bairros = ["Todos"] + sorted(df_full["bairro"].unique())
    bairro_sel = st.selectbox("🏘️ Bairro", bairros)

    naturezas = ["Todas"] + sorted(df_full["natureza_acidente"].unique())
    nat_sel = st.selectbox("💥 Natureza do Acidente", naturezas)

    vitimas_ops = df_full["vitimas"].unique().tolist()
    vit_sel = st.multiselect("🩺 Vítimas", vitimas_ops, default=vitimas_ops)

    veic_ops = df_full["tipo_veiculo"].unique().tolist()
    veic_sel = st.multiselect("🚗 Tipo de Veículo", veic_ops, default=veic_ops)

    st.markdown("---")
    st.caption("📂 Fonte: SIAT / AMC Fortaleza\n\ndados.fortaleza.ce.gov.br")

# ── Filtro ─────────────────────────────────────────────────────
df = df_full[
    df_full["ano"].isin(anos_sel) &
    df_full["vitimas"].isin(vit_sel) &
    df_full["tipo_veiculo"].isin(veic_sel)
]
if bairro_sel != "Todos":
    df = df[df["bairro"] == bairro_sel]
if nat_sel != "Todas":
    df = df[df["natureza_acidente"] == nat_sel]

# ── Cabeçalho ──────────────────────────────────────────────────
st.markdown("# 🚦 Análise de Acidentes de Trânsito — Fortaleza")
st.markdown("##### Disciplina: Tópicos de Big Data em Python &nbsp;·&nbsp; 2020–2024")
st.markdown("---")

if len(df) == 0:
    st.warning("Nenhum dado encontrado com os filtros selecionados.")
    st.stop()

# ── KPIs ───────────────────────────────────────────────────────
obitos   = len(df[df["vitimas"] == "Obito"])
graves   = len(df[df["vitimas"] == "Ferido grave"])
hora_p   = df["hora_int"].value_counts().idxmax()
logr_p   = df["logradouro"].value_counts().idxmax()
bairro_p = df["bairro"].value_counts().idxmax()
logr_s   = (logr_p[:24] + "…") if len(logr_p) > 24 else logr_p

c1,c2,c3,c4,c5 = st.columns(5)
kpis = [
    (c1, str(f"{len(df):,}"),     "Total de Acidentes",    "kpi-card"),
    (c2, str(obitos),             "Óbitos Registrados",    "kpi-card kpi-card4"),
    (c3, str(graves),             "Feridos Graves",        "kpi-card kpi-card2"),
    (c4, f"{hora_p}h",            "Hora de Maior Risco",   "kpi-card kpi-card3"),
    (c5, bairro_p,                "Bairro Mais Crítico",   "kpi-card kpi-card5"),
]
for col, val, label, cls in kpis:
    col.markdown(f"""
    <div class="{cls}">
      <div class="kpi-val">{val}</div>
      <div class="kpi-label">{label}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Linha 1: Logradouros + Hora ────────────────────────────────
col_a, col_b = st.columns([1.15, 1])

with col_a:
    st.subheader("📍 Top 15 Logradouros")
    top = df["logradouro"].value_counts().head(15).reset_index()
    top.columns = ["logradouro","total"]
    fig1 = px.bar(
        top.sort_values("total"), x="total", y="logradouro",
        orientation="h", color="total",
        color_continuous_scale=["#1a237e","#4D9DE0","#FF6B35","#FFD166"],
        template="plotly_dark",
        hover_data={"logradouro":True,"total":True},
    )
    fig1.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        coloraxis_showscale=False, margin=dict(l=0,r=10,t=10,b=10),
        yaxis_title="", xaxis_title="Nº de Acidentes",
    )
    st.plotly_chart(fig1, use_container_width=True)

with col_b:
    st.subheader("🕐 Acidentes por Hora do Dia")
    hora_df = df["hora_int"].value_counts().sort_index().reset_index()
    hora_df.columns = ["hora","total"]
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(
        x=hora_df["hora"], y=hora_df["total"],
        mode="lines+markers", fill="tozeroy",
        line=dict(color="#FF6B35", width=2.5),
        marker=dict(size=5, color="#FF6B35"),
        fillcolor="rgba(255,107,53,0.15)",
        name="Acidentes",
    ))
    fig2.add_vline(x=hora_p, line_dash="dash", line_color="#FFD166",
                   annotation_text=f"Pico: {hora_p}h",
                   annotation_font_color="#FFD166")
    fig2.update_layout(
        template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        margin=dict(l=0,r=10,t=10,b=10), showlegend=False,
        xaxis=dict(tickmode="linear", dtick=2, title="Hora"),
        yaxis_title="Nº de Acidentes",
    )
    st.plotly_chart(fig2, use_container_width=True)

# ── Linha 2: Heatmap + Natureza ────────────────────────────────
col_c, col_d = st.columns(2)

with col_c:
    st.subheader("🗓️ Heatmap — Hora × Dia da Semana")
    dias_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    dias_pt    = ["Seg","Ter","Qua","Qui","Sex","Sáb","Dom"]
    df2 = df.copy()
    df2["dia_cat"] = pd.Categorical(df2["dia_semana"], categories=dias_order, ordered=True)
    pivot = df2.pivot_table(index="dia_cat", columns="hora_int",
                            values="natureza_acidente", aggfunc="count", fill_value=0)
    pivot.index = dias_pt
    fig3 = px.imshow(
        pivot, color_continuous_scale="YlOrRd",
        aspect="auto", template="plotly_dark",
        labels={"x":"Hora","y":"Dia","color":"Acidentes"},
    )
    fig3.update_layout(paper_bgcolor="#0d1117", margin=dict(l=0,r=0,t=10,b=0))
    st.plotly_chart(fig3, use_container_width=True)

with col_d:
    st.subheader("💥 Natureza dos Acidentes")
    nat_df = df["natureza_acidente"].value_counts().reset_index()
    nat_df.columns = ["natureza","total"]
    fig4 = px.bar(
        nat_df, x="total", y="natureza", orientation="h",
        color="total",
        color_continuous_scale=["#4D9DE0","#FF6B35","#EF476F"],
        template="plotly_dark",
    )
    fig4.update_layout(
        paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
        coloraxis_showscale=False, margin=dict(l=0,r=10,t=10,b=10),
        yaxis_title="", xaxis_title="Quantidade",
    )
    st.plotly_chart(fig4, use_container_width=True)

# ── Linha 3: Vítimas + Veículos ────────────────────────────────
col_e, col_f = st.columns(2)

with col_e:
    st.subheader("🩺 Distribuição de Vítimas")
    vit_df = df["vitimas"].value_counts().reset_index()
    vit_df.columns = ["vitimas","total"]
    fig5 = px.pie(
        vit_df, values="total", names="vitimas",
        color_discrete_sequence=["#3BB273","#FFD166","#FF6B35","#EF476F"],
        template="plotly_dark", hole=0.48,
    )
    fig5.update_layout(paper_bgcolor="#0d1117", margin=dict(l=0,r=0,t=10,b=0),
                       legend=dict(font=dict(color="#e6edf3")))
    st.plotly_chart(fig5, use_container_width=True)

with col_f:
    st.subheader("🚗 Tipo de Veículo Envolvido")
    veic_df = df["tipo_veiculo"].value_counts().reset_index()
    veic_df.columns = ["veiculo","total"]
    fig6 = px.pie(
        veic_df, values="total", names="veiculo",
        color_discrete_sequence=["#FF6B35","#4D9DE0","#3BB273","#FFD166","#EF476F","#9B5DE5"],
        template="plotly_dark", hole=0.48,
    )
    fig6.update_layout(paper_bgcolor="#0d1117", margin=dict(l=0,r=0,t=10,b=0),
                       legend=dict(font=dict(color="#e6edf3")))
    st.plotly_chart(fig6, use_container_width=True)

# ── Linha 4: Mapa ──────────────────────────────────────────────
st.subheader("🗺️ Mapa de Calor — Distribuição Geográfica")
peso_map = {"Sem vitimas":1,"Ferido leve":3,"Ferido grave":6,"Obito":10}
df_m = df.copy()
df_m["peso"] = df_m["vitimas"].map(peso_map).fillna(1)

mapa = folium.Map(location=[-3.7327,-38.5270], zoom_start=12, tiles="CartoDB dark_matter")
heat = df_m[["latitude","longitude","peso"]].dropna().values.tolist()
HeatMap(heat, radius=18, blur=20,
        gradient={0.2:"#1a237e",0.5:"#FF6B35",0.8:"#FFD166",1:"#EF476F"}).add_to(mapa)
st_folium(mapa, width="100%", height=430, returned_objects=[])

# ── Linha 5: Série temporal ────────────────────────────────────
st.subheader("📈 Evolução Mensal de Acidentes por Ano")
mensal = df.groupby(["ano","mes"]).size().reset_index(name="total")
mensal["periodo"] = mensal["ano"].astype(str) + "-" + mensal["mes"].astype(str).str.zfill(2)
fig7 = px.line(
    mensal, x="periodo", y="total", color="ano",
    markers=True, template="plotly_dark",
    color_discrete_sequence=["#FF6B35","#4D9DE0","#3BB273","#FFD166","#EF476F"],
)
fig7.update_layout(
    paper_bgcolor="#0d1117", plot_bgcolor="#161b22",
    margin=dict(l=0,r=0,t=10,b=0),
    xaxis_title="Período", yaxis_title="Nº de Acidentes",
    xaxis=dict(tickangle=45),
)
st.plotly_chart(fig7, use_container_width=True)

# ── Tabela + Download ──────────────────────────────────────────
with st.expander("📋 Ver dados brutos filtrados"):
    cols_show = ["id_sinistro","data","hora","logradouro","bairro",
                 "natureza_acidente","tipo_veiculo","vitimas",
                 "condicao_via","iluminacao","veiculos_envolvidos"]
    st.dataframe(
        df[cols_show].sort_values("data", ascending=False),
        use_container_width=True, height=320,
    )
    st.download_button(
        "⬇️ Baixar CSV filtrado",
        df.to_csv(index=False).encode("utf-8-sig"),
        "acidentes_fortaleza_filtrado.csv",
        "text/csv",
    )

st.markdown("---")
st.caption(
    "🎓 Trabalho Acadêmico — Tópicos de Big Data em Python &nbsp;|&nbsp; "
    "Dados baseados no SIAT/AMC Fortaleza (simulados para fins educacionais) &nbsp;|&nbsp; "
    "Referência: dados.fortaleza.ce.gov.br"
)
