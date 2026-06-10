# ============================================================
#  mapa.py  —  Mapa interativo de calor com Folium
#  Gera mapa_acidentes.html e abre no navegador
# ============================================================

import pandas as pd
import folium
from folium.plugins import HeatMap, MarkerCluster, MiniMap
import webbrowser, os

print("Carregando dados...")
df = pd.read_csv("acidentes_fortaleza.csv")

# ── Peso por gravidade ─────────────────────────────────────────
peso_vitimas = {
    "Sem vitimas":  1,
    "Ferido leve":  3,
    "Ferido grave": 6,
    "Obito":        10,
}
df["peso"] = df["vitimas"].map(peso_vitimas).fillna(1)

# ── Mapa base ──────────────────────────────────────────────────
mapa = folium.Map(
    location=[-3.7327, -38.5270],
    zoom_start=12,
    tiles="CartoDB dark_matter",
)

# ── Camada 1: Heatmap ──────────────────────────────────────────
heat_data = df[["latitude","longitude","peso"]].dropna().values.tolist()
HeatMap(
    heat_data,
    name="🔥 Mapa de Calor",
    min_opacity=0.25,
    radius=20,
    blur=22,
    max_zoom=15,
    gradient={
        0.15: "#0d1117",
        0.35: "#1a237e",
        0.55: "#FF6B35",
        0.80: "#FFD166",
        1.00: "#EF476F",
    },
).add_to(mapa)

# ── Camada 2: Marcadores por natureza ─────────────────────────
cores_natureza = {
    "Colisao traseira":          "blue",
    "Colisao lateral":           "cadetblue",
    "Atropelamento de pedestre": "red",
    "Abalroamento":              "orange",
    "Colisao frontal":           "darkred",
    "Capotamento":               "purple",
    "Saida de pista":            "green",
    "Atropelamento de animal":   "lightgreen",
}

icones_natureza = {
    "Colisao traseira":          "car",
    "Colisao lateral":           "car",
    "Atropelamento de pedestre": "person-walking",
    "Abalroamento":              "car",
    "Colisao frontal":           "car",
    "Capotamento":               "car-burst",
    "Saida de pista":            "road",
    "Atropelamento de animal":   "paw",
}

cluster = MarkerCluster(name="📍 Pontos de Acidente").add_to(mapa)
amostra = df.sample(min(500, len(df)), random_state=42)

for _, row in amostra.iterrows():
    cor   = cores_natureza.get(row["natureza_acidente"], "gray")
    popup = f"""
    <div style='font-family:sans-serif;font-size:12px;min-width:200px;padding:4px'>
        <b style='color:#FF6B35;font-size:13px'>📍 {row['logradouro']}</b><br>
        <hr style='border-color:#444;margin:4px 0'>
        <b>Bairro:</b> {row['bairro']}<br>
        <b>Data:</b> {row['data']} &nbsp; <b>Hora:</b> {row['hora'][:5]}<br>
        <b>Natureza:</b> {row['natureza_acidente']}<br>
        <b>Veículo:</b> {row['tipo_veiculo']}<br>
        <b>Vítimas:</b> <span style='color:{"#EF476F" if row["vitimas"] in ["Ferido grave","Obito"] else "#3BB273"}'>{row['vitimas']}</span><br>
        <b>Via:</b> {row['condicao_via']} &nbsp; <b>Iluminação:</b> {row['iluminacao']}<br>
        <b>Veículos envolvidos:</b> {row['veiculos_envolvidos']}
    </div>"""
    folium.Marker(
        location=[row["latitude"], row["longitude"]],
        popup=folium.Popup(popup, max_width=260),
        icon=folium.Icon(color=cor, icon="car", prefix="fa"),
    ).add_to(cluster)

# ── Minimapa ───────────────────────────────────────────────────
MiniMap(toggle_display=True, position="bottomright").add_to(mapa)

# ── Legenda ────────────────────────────────────────────────────
legenda = """
<div style="position:fixed;bottom:40px;left:40px;z-index:1000;
    background:rgba(13,17,23,0.93);padding:16px 20px;
    border-radius:12px;border:1px solid #30363d;
    font-family:sans-serif;color:#e6edf3;font-size:12px;min-width:200px">
  <b style="font-size:14px;color:#FF6B35">🚦 Legenda</b>
  <hr style="border-color:#30363d;margin:8px 0">
  <b>Tipo de Acidente</b><br>
  🔵 Colisão traseira / lateral<br>
  🔴 Atropelamento de pedestre<br>
  🟠 Abalroamento<br>
  🟣 Capotamento / Col. frontal<br>
  🟢 Saída de pista / animal<br>
  <hr style="border-color:#30363d;margin:8px 0">
  <b>Intensidade do Calor</b><br>
  <span style="color:#1a237e">■</span> Baixa &nbsp;
  <span style="color:#FF6B35">■</span> Média &nbsp;
  <span style="color:#EF476F">■</span> Alta<br>
  <i style="color:#8b949e;font-size:11px">Intensidade = gravidade da vítima</i>
</div>"""

titulo = """
<div style="position:fixed;top:16px;left:50%;transform:translateX(-50%);
    z-index:1000;background:rgba(13,17,23,0.92);
    padding:10px 28px;border-radius:10px;
    border:1.5px solid #FF6B35;font-family:sans-serif;
    color:#e6edf3;font-size:15px;font-weight:bold;white-space:nowrap">
  🗺️ Acidentes de Trânsito — Fortaleza (2020–2024) &nbsp;·&nbsp;
  <span style="color:#FF6B35">{:,} registros</span>
</div>""".format(len(df))

mapa.get_root().html.add_child(folium.Element(legenda))
mapa.get_root().html.add_child(folium.Element(titulo))
folium.LayerControl(collapsed=False).add_to(mapa)

# ── Salva e abre ───────────────────────────────────────────────
mapa.save("mapa_acidentes.html")
print(f"✅  mapa_acidentes.html gerado ({len(df):,} registros, {len(amostra)} marcadores)")
webbrowser.open(f"file://{os.path.abspath('mapa_acidentes.html')}")
