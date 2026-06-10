# ============================================================
#  analise.py  —  Análise exploratória completa
#  Gera gráficos estáticos com matplotlib e seaborn
#  Execute após gerar_dados.py
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import numpy as np

# ── Tema visual ────────────────────────────────────────────────
FUNDO     = "#0d1117"
PAINEL    = "#161b22"
LARANJA   = "#FF6B35"
AZUL      = "#4D9DE0"
VERDE     = "#3BB273"
AMARELO   = "#FFD166"
ROSA      = "#EF476F"
TEXTO     = "#e6edf3"
TEXTO2    = "#8b949e"
GRADE     = "#21262d"

plt.rcParams.update({
    "figure.facecolor":  FUNDO,
    "axes.facecolor":    PAINEL,
    "axes.labelcolor":   TEXTO,
    "xtick.color":       TEXTO2,
    "ytick.color":       TEXTO2,
    "text.color":        TEXTO,
    "grid.color":        GRADE,
    "grid.linewidth":    0.5,
    "axes.titlecolor":   TEXTO,
    "axes.titlesize":    12,
    "axes.titleweight":  "bold",
    "axes.spines.top":   False,
    "axes.spines.right": False,
    "axes.edgecolor":    GRADE,
    "font.family":       "DejaVu Sans",
})

# ── Dados ──────────────────────────────────────────────────────
df = pd.read_csv("acidentes_fortaleza.csv")
df["data"] = pd.to_datetime(df["data"])

DIAS_ORDER = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
DIAS_PT    = ["Seg","Ter","Qua","Qui","Sex","Sáb","Dom"]
MESES_PT   = ["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"]

print("=" * 55)
print("  ANÁLISE DE ACIDENTES — FORTALEZA")
print("=" * 55)
print(f"  Total de registros : {len(df):,}")
print(f"  Período            : {df['data'].min().date()} → {df['data'].max().date()}")
print(f"  Logradouros únicos : {df['logradouro'].nunique()}")

# ══════════════════════════════════════════════════════════════
# FIGURA 1 — Visão geral: logradouros + hora do dia
# ══════════════════════════════════════════════════════════════
fig = plt.figure(figsize=(16, 7), facecolor=FUNDO)
gs  = gridspec.GridSpec(1, 2, figure=fig, wspace=0.35)
fig.suptitle("Análise de Acidentes de Trânsito — Fortaleza  |  2020–2024",
             fontsize=14, color=TEXTO, fontweight="bold", y=1.01)

# Top 12 logradouros
ax1 = fig.add_subplot(gs[0])
top = df["logradouro"].value_counts().head(12).sort_values()
cores = [LARANJA if i == len(top)-1 else AZUL for i in range(len(top))]
bars = ax1.barh(top.index, top.values, color=cores, height=0.6, zorder=2)
ax1.set_title("Top 12 Logradouros com Mais Acidentes")
ax1.set_xlabel("Número de Acidentes")
ax1.grid(axis="x", zorder=1)
for bar, v in zip(bars, top.values):
    ax1.text(v + 3, bar.get_y() + bar.get_height()/2,
             str(v), va="center", fontsize=8, color=TEXTO2)

# Distribuição por hora
ax2 = fig.add_subplot(gs[1])
hora_c = df["hora_int"].value_counts().sort_index()
ax2.fill_between(hora_c.index, hora_c.values, alpha=0.25, color=LARANJA)
ax2.plot(hora_c.index, hora_c.values, color=LARANJA, linewidth=2.2,
         marker="o", markersize=4, zorder=3)
pico = hora_c.idxmax()
ax2.axvline(pico, color=AMARELO, linestyle="--", linewidth=1.5,
            label=f"Pico: {pico}h ({hora_c[pico]} acidentes)")
ax2.set_title("Distribuição por Hora do Dia")
ax2.set_xlabel("Hora")
ax2.set_ylabel("Nº de Acidentes")
ax2.set_xticks(range(0, 24, 2))
ax2.legend(facecolor=PAINEL, labelcolor=TEXTO, fontsize=9)
ax2.grid(axis="y", zorder=1)

plt.tight_layout()
plt.savefig("fig1_logradouros_hora.png", dpi=150, bbox_inches="tight", facecolor=FUNDO)
plt.show()
print("✅  fig1_logradouros_hora.png")

# ══════════════════════════════════════════════════════════════
# FIGURA 2 — Heatmap hora × dia da semana
# ══════════════════════════════════════════════════════════════
fig2, ax = plt.subplots(figsize=(14, 5), facecolor=FUNDO)
df["dia_cat"] = pd.Categorical(df["dia_semana"], categories=DIAS_ORDER, ordered=True)
pivot = df.pivot_table(index="dia_cat", columns="hora_int",
                       values="natureza_acidente", aggfunc="count", fill_value=0)
pivot.index = DIAS_PT

sns.heatmap(pivot, ax=ax, cmap="YlOrRd", linewidths=0.2, linecolor=FUNDO,
            cbar_kws={"label": "Nº de Acidentes", "shrink": 0.8})
ax.set_title("Mapa de Calor — Acidentes por Hora × Dia da Semana",
             fontsize=13, color=TEXTO, pad=14)
ax.set_xlabel("Hora do Dia", color=TEXTO)
ax.set_ylabel("", color=TEXTO)
ax.tick_params(colors=TEXTO2)
ax.collections[0].colorbar.ax.yaxis.label.set_color(TEXTO2)
ax.collections[0].colorbar.ax.tick_params(colors=TEXTO2)

plt.tight_layout()
plt.savefig("fig2_heatmap_hora_dia.png", dpi=150, bbox_inches="tight", facecolor=FUNDO)
plt.show()
print("✅  fig2_heatmap_hora_dia.png")

# ══════════════════════════════════════════════════════════════
# FIGURA 3 — Natureza do acidente + tipo de veículo
# ══════════════════════════════════════════════════════════════
fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(15, 6), facecolor=FUNDO)
fig3.suptitle("Natureza dos Acidentes e Veículos Envolvidos",
              fontsize=13, color=TEXTO, fontweight="bold")

nat = df["natureza_acidente"].value_counts()
palette = [LARANJA, AZUL, VERDE, AMARELO, ROSA, "#9B5DE5", "#00BBF9", "#F15BB5"]
sns.barplot(x=nat.values, y=nat.index, palette=palette[:len(nat)], ax=ax3a)
ax3a.set_title("Por Natureza do Acidente")
ax3a.set_xlabel("Quantidade")
ax3a.set_ylabel("")
ax3a.grid(axis="x", zorder=1)

veic = df["tipo_veiculo"].value_counts()
wedge_colors = [LARANJA, AZUL, VERDE, AMARELO, ROSA, "#9B5DE5"]
wedges, texts, autotexts = ax3b.pie(
    veic.values, labels=veic.index,
    autopct="%1.1f%%", colors=wedge_colors[:len(veic)],
    startangle=130, wedgeprops={"edgecolor": FUNDO, "linewidth": 2},
)
for t in texts + autotexts:
    t.set_color(TEXTO)
    t.set_fontsize(9)
ax3b.set_title("Por Tipo de Veículo")

plt.tight_layout()
plt.savefig("fig3_natureza_veiculo.png", dpi=150, bbox_inches="tight", facecolor=FUNDO)
plt.show()
print("✅  fig3_natureza_veiculo.png")

# ══════════════════════════════════════════════════════════════
# FIGURA 4 — Vítimas por bairro (top 10) + condição da via
# ══════════════════════════════════════════════════════════════
fig4, (ax4a, ax4b) = plt.subplots(1, 2, figsize=(15, 6), facecolor=FUNDO)
fig4.suptitle("Vítimas por Bairro e Condição da Via",
              fontsize=13, color=TEXTO, fontweight="bold")

graves = df[df["vitimas"].isin(["Ferido grave","Obito"])]
bairro_graves = graves["bairro"].value_counts().head(10).sort_values()
cores_b = [ROSA if i == len(bairro_graves)-1 else "#9B5DE5" for i in range(len(bairro_graves))]
ax4a.barh(bairro_graves.index, bairro_graves.values, color=cores_b, height=0.6, zorder=2)
ax4a.set_title("Top 10 Bairros — Acidentes com Vítimas Graves ou Óbito")
ax4a.set_xlabel("Quantidade")
ax4a.grid(axis="x", zorder=1)

via = df["condicao_via"].value_counts()
ax4b.bar(via.index, via.values,
         color=[VERDE, AZUL, AMARELO, LARANJA][:len(via)], zorder=2)
ax4b.set_title("Distribuição por Condição da Via")
ax4b.set_ylabel("Nº de Acidentes")
ax4b.grid(axis="y", zorder=1)
for i, v in enumerate(via.values):
    ax4b.text(i, v + 8, str(v), ha="center", fontsize=9, color=TEXTO2)

plt.tight_layout()
plt.savefig("fig4_bairros_via.png", dpi=150, bbox_inches="tight", facecolor=FUNDO)
plt.show()
print("✅  fig4_bairros_via.png")

# ══════════════════════════════════════════════════════════════
# FIGURA 5 — Série temporal mensal por ano
# ══════════════════════════════════════════════════════════════
fig5, ax5 = plt.subplots(figsize=(14, 5), facecolor=FUNDO)
mensal = df.groupby(["ano","mes"]).size().reset_index(name="total")
cores_anos = [LARANJA, AZUL, VERDE, AMARELO, ROSA]

for i, ano in enumerate(sorted(mensal["ano"].unique())):
    sub = mensal[mensal["ano"] == ano]
    ax5.plot(sub["mes"], sub["total"], marker="o", linewidth=2,
             markersize=5, label=str(ano), color=cores_anos[i])
    ax5.fill_between(sub["mes"], sub["total"], alpha=0.07, color=cores_anos[i])

ax5.set_title("Evolução Mensal de Acidentes por Ano", fontsize=13, color=TEXTO, pad=10)
ax5.set_xlabel("Mês")
ax5.set_ylabel("Nº de Acidentes")
ax5.set_xticks(range(1,13))
ax5.set_xticklabels(MESES_PT)
ax5.legend(title="Ano", facecolor=PAINEL, labelcolor=TEXTO, title_fontsize=9)
ax5.grid(axis="y", zorder=1)

plt.tight_layout()
plt.savefig("fig5_serie_temporal.png", dpi=150, bbox_inches="tight", facecolor=FUNDO)
plt.show()
print("✅  fig5_serie_temporal.png")

print(f"\n🎉  Análise concluída! 5 gráficos gerados.")
