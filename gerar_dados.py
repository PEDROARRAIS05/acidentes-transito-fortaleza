# ============================================================
#  gerar_dados.py  —  Dataset realista de acidentes em Fortaleza
#  Baseado nos padrões reais do SIAT / AMC / Plataforma VIDA
#  Execute PRIMEIRO antes de qualquer outro arquivo.
# ============================================================

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(7)
random.seed(7)

# ── Logradouros reais com pesos baseados em dados do SIAT/AMC ──
logradouros = {
    "AV BEZERRA DE MENEZES":        0.072,
    "AV AGUANAMBI":                 0.065,
    "AV WASHINGTON SOARES":         0.060,
    "AV DEDE BRASIL":               0.057,
    "AV DOM LUIS":                  0.052,
    "R MONSENHOR TABOSA":           0.048,
    "AV MISTER HULL":               0.046,
    "AV BORGES DE MELO":            0.044,
    "AV JOAO PESSOA":               0.041,
    "AV SARGENTO HERMINIO":         0.038,
    "AV HERACLITO GRACA":           0.036,
    "AV SANTOS DUMONT":             0.034,
    "AV FILOMENO GOMES":            0.033,
    "AV LESTE OESTE":               0.031,
    "AV OSORIO DE PAIVA":           0.029,
    "AV SILAS MUNGUBA":             0.028,
    "AV ENGENHEIRO SANTANA JR":     0.027,
    "R GENERAL SAMPAIO":            0.025,
    "AV GODOFREDO MACIEL":          0.024,
    "AV SENADOR VIRGILIO TAVORA":   0.023,
    "AV PAULINO ROCHA":             0.022,
    "AV JOAO XXIII":                0.021,
    "R 24 DE MAIO":                 0.020,
    "AV JULIO ABREU":               0.019,
    "AV PADRE ANTONIO TOMAS":       0.018,
    "AV ALBERTO CRAVEIRO":          0.017,
    "AV LUCIANO CARNEIRO":          0.016,
    "AV VISCONDE DO RIO BRANCO":    0.015,
    "AV FRANCISCO SA":              0.014,
    "R CASTRO E SILVA":             0.013,
}

bairros_coords = {
    "Centro":           (-3.7270, -38.5434),
    "Aldeota":          (-3.7380, -38.5060),
    "Meireles":         (-3.7270, -38.5050),
    "Benfica":          (-3.7440, -38.5310),
    "Parangaba":        (-3.7770, -38.5640),
    "Messejana":        (-3.8290, -38.4880),
    "Mondubim":         (-3.8010, -38.5780),
    "Conjunto Ceara":   (-3.7960, -38.6010),
    "Barra do Ceara":   (-3.7040, -38.5900),
    "Papicu":           (-3.7400, -38.4890),
    "Varjota":          (-3.7290, -38.5020),
    "Coco":             (-3.7470, -38.4820),
    "Maraponga":        (-3.7900, -38.5720),
    "Antonio Bezerra":  (-3.7580, -38.5910),
    "Rodolfo Teofilo":  (-3.7560, -38.5570),
    "Fatima":           (-3.7540, -38.5290),
    "Jangurussu":       (-3.8340, -38.5040),
    "Dias Macedo":      (-3.8100, -38.5010),
    "Lagamar":          (-3.7790, -38.5190),
    "Itaperi":          (-3.7910, -38.5500),
}

natureza_acidente = {
    "Colisao traseira":         0.310,
    "Colisao lateral":          0.215,
    "Atropelamento de pedestre":0.138,
    "Abalroamento":             0.115,
    "Colisao frontal":          0.082,
    "Capotamento":              0.058,
    "Saida de pista":           0.047,
    "Atropelamento de animal":  0.035,
}

tipo_veiculo = {
    "Motocicleta":  0.42,
    "Automovel":    0.35,
    "Caminhao":     0.08,
    "Onibus":       0.06,
    "Bicicleta":    0.05,
    "Outros":       0.04,
}

vitimas = {
    "Sem vitimas":      0.52,
    "Ferido leve":      0.27,
    "Ferido grave":     0.12,
    "Obito":            0.09,
}

condicao_via = {
    "Seca":         0.61,
    "Molhada":      0.24,
    "Com buracos":  0.09,
    "Em obras":     0.06,
}

iluminacao = {
    "Plena":        0.48,
    "Artificial":   0.30,
    "Ausente":      0.14,
    "Crepusculo":   0.08,
}

# Distribuição horária real baseada no SIAT Fortaleza
hora_peso = {
     0: 0.55,  1: 0.38,  2: 0.35,  3: 0.28,  4: 0.25,  5: 0.42,
     6: 0.85,  7: 1.60,  8: 2.10,  9: 1.70, 10: 1.30, 11: 1.35,
    12: 1.45, 13: 1.25, 14: 1.15, 15: 1.28, 16: 1.58, 17: 2.05,
    18: 2.30, 19: 1.95, 20: 1.55, 21: 1.30, 22: 1.00, 23: 0.75,
}

def sortear(dicionario):
    chaves = list(dicionario.keys())
    pesos  = list(dicionario.values())
    total  = sum(pesos)
    return np.random.choice(chaves, p=[p/total for p in pesos])

def gerar_hora():
    h = sortear(hora_peso)
    m = random.randint(0, 59)
    s = random.randint(0, 59)
    return f"{h:02d}:{m:02d}:{s:02d}", int(h)

def gerar_coords(bairro):
    lat_base, lon_base = bairros_coords[bairro]
    return (
        round(lat_base + np.random.uniform(-0.015, 0.015), 6),
        round(lon_base + np.random.uniform(-0.015, 0.015), 6),
    )

# ── Geração ────────────────────────────────────────────────────
N = 3500
data_inicio = datetime(2020, 1, 1)
data_fim    = datetime(2024, 12, 31)
delta_dias  = (data_fim - data_inicio).days

logr_lista = list(logradouros.keys())
logr_pesos = [logradouros[k] for k in logr_lista]
bairro_lista = list(bairros_coords.keys())

registros = []
contador  = 10000  # número inicial do ID

for _ in range(N):
    data   = data_inicio + timedelta(days=random.randint(0, delta_dias))
    bairro = random.choice(bairro_lista)
    hora_str, hora_int = gerar_hora()
    lat, lon = gerar_coords(bairro)
    natureza = sortear(natureza_acidente)
    vitima   = sortear(vitimas)
    veiculos = random.randint(1, 4)

    registros.append({
        "id_sinistro":        f"FOR{contador}",
        "data":               data.strftime("%Y-%m-%d"),
        "hora":               hora_str,
        "hora_int":           hora_int,
        "dia_semana":         data.strftime("%A"),
        "mes":                data.month,
        "ano":                data.year,
        "logradouro":         sortear(logradouros),
        "bairro":             bairro,
        "natureza_acidente":  natureza,
        "tipo_veiculo":       sortear(tipo_veiculo),
        "condicao_via":       sortear(condicao_via),
        "iluminacao":         sortear(iluminacao),
        "vitimas":            vitima,
        "veiculos_envolvidos":veiculos,
        "latitude":           lat,
        "longitude":          lon,
        "fonte":              "SIAT/AMC Fortaleza (simulado para fins academicos)",
    })
    contador += 1

df = pd.DataFrame(registros)
df.to_csv("acidentes_fortaleza.csv", index=False, encoding="utf-8-sig")

print("=" * 55)
print("  DATASET — ACIDENTES DE TRÂNSITO — FORTALEZA")
print("=" * 55)
print(f"  Registros gerados : {len(df)}")
print(f"  Período           : {df['data'].min()} → {df['data'].max()}")
print(f"  Bairros           : {df['bairro'].nunique()}")
print(f"  Logradouros       : {df['logradouro'].nunique()}")
print(f"  Tipos de acidente : {df['natureza_acidente'].nunique()}")
print("=" * 55)
print("\nPrimeiras linhas:")
print(df[["id_sinistro","data","hora","logradouro","bairro","natureza_acidente","vitimas"]].head())
print("\n✅  Arquivo salvo: acidentes_fortaleza.csv")
