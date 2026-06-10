# 🚦 Análise de Acidentes de Trânsito — Fortaleza
> Projeto educacional para a cadeira de Tópicos de Big Data em Python

---

## 📁 Estrutura do Projeto

```
acidentes_fortaleza/
│
├── gerar_dados.py      # 1️⃣  Gera o dataset simulado (CSV)
├── analise.py          # 2️⃣  Gráficos com matplotlib e seaborn
├── mapa.py             # 3️⃣  Mapa interativo com folium
├── dashboard.py        # 4️⃣  Dashboard completo com Streamlit
├── requirements.txt    # Dependências do projeto
└── README.md           # Este arquivo
```

---

## 🚀 Como Rodar (passo a passo)

### 1. Abrir o terminal no VSCode
> Menu: **Terminal → New Terminal**

### 2. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 3. Gerar os dados simulados
```bash
python gerar_dados.py
```
Isso criará o arquivo `acidentes_fortaleza.csv` na pasta.

### 4. Rodar a análise com gráficos estáticos
```bash
python analise.py
```
Gera 4 gráficos e salva como `.png` na pasta.

### 5. Rodar o mapa interativo
```bash
python mapa.py
```
Abre `mapa_acidentes.html` automaticamente no navegador.

### 6. Rodar o dashboard completo ⭐
```bash
streamlit run dashboard.py
```
Abre no navegador em `http://localhost:8501`

---

## 👥 Sugestão de Divisão do Trabalho

| Pessoa | Arquivo(s)            | Responsabilidade                          |
|--------|-----------------------|-------------------------------------------|
| 1      | `gerar_dados.py`      | Coleta e limpeza dos dados reais          |
| 2      | `mapa.py`             | Análise geográfica e mapa de calor        |
| 3      | `analise.py` (hora/dia)| Análise temporal (hora, dia, mês)       |
| 4      | `analise.py` (tipo)   | Análise por tipo e severidade             |
| 5      | `dashboard.py`        | Dashboard e apresentação final            |

---

## 🔗 Fontes de Dados Reais

- **Portal Dados Abertos Fortaleza:** https://dados.fortaleza.ce.gov.br/dataset/sinistros-transito
- **Plataforma VIDA (AMC):** https://vida.centralamc.com.br
- **Observatório UNIFOR:** https://unifor.br/web/osv/estatisticas
- **DETRAN-CE:** https://www.detran.ce.gov.br/estatisticas/

---

## 🛠️ Tecnologias Utilizadas

| Biblioteca       | Para que serve                              |
|------------------|---------------------------------------------|
| `pandas`         | Leitura, limpeza e manipulação dos dados    |
| `numpy`          | Operações numéricas e geração de dados      |
| `matplotlib`     | Gráficos estáticos (barras, linha, pizza)   |
| `seaborn`        | Heatmap e gráficos estatísticos             |
| `plotly`         | Gráficos interativos no dashboard           |
| `folium`         | Mapa de calor geoespacial interativo        |
| `streamlit`      | Dashboard web interativo                    |
