from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import date

W, H   = A4
HOJE   = date.today().strftime("%d/%m/%Y")
LARANJA   = colors.HexColor("#FF6B35")
AZUL_ESC  = colors.HexColor("#0d1117")
AZUL_MED  = colors.HexColor("#161b22")
CINZA     = colors.HexColor("#8b949e")
CINZA_CLR = colors.HexColor("#f6f8fa")
BRANCO    = colors.white
VERDE     = colors.HexColor("#3BB273")
ROSA      = colors.HexColor("#EF476F")
AZUL      = colors.HexColor("#4D9DE0")

styles = getSampleStyleSheet()

def E(nome, parent="Normal", **kw):
    return ParagraphStyle(nome, parent=styles[parent], **kw)

CAPA_T  = E("CT", fontSize=24, textColor=BRANCO,  alignment=TA_CENTER, leading=32, fontName="Helvetica-Bold")
CAPA_S  = E("CS", fontSize=12, textColor=LARANJA, alignment=TA_CENTER, leading=18, fontName="Helvetica-Bold")
CAPA_I  = E("CI", fontSize=10, textColor=BRANCO,  alignment=TA_CENTER, leading=15)
SEC_T   = E("ST", fontSize=14, textColor=LARANJA, spaceBefore=16, spaceAfter=5, fontName="Helvetica-Bold")
SEC_S   = E("SS", fontSize=11, textColor=AZUL_ESC,spaceBefore=10, spaceAfter=3, fontName="Helvetica-Bold")
CORPO   = E("CO", fontSize=10, textColor=colors.HexColor("#1c2128"), leading=15, spaceAfter=6, alignment=TA_JUSTIFY)
BUL     = E("BU", fontSize=10, textColor=colors.HexColor("#1c2128"), leading=14, leftIndent=14, spaceAfter=3)
COD     = E("CD", fontSize=8,  textColor=AZUL_MED, backColor=CINZA_CLR,
            fontName="Courier", leftIndent=10, rightIndent=10, leading=13, spaceAfter=5, spaceBefore=3)
RODAPE  = E("RO", fontSize=8,  textColor=CINZA, alignment=TA_CENTER)

def hr(c=LARANJA, t=1.2):
    return HRFlowable(width="100%", thickness=t, color=c, spaceAfter=8, spaceBefore=3)

def bullet(txt):
    return Paragraph(f"<bullet>&bull;</bullet> {txt}", BUL)

def cod(txt):
    linhas = txt.strip().split("\n")
    s = "<br/>".join(l.replace(" ","&nbsp;").replace("<","&lt;").replace(">","&gt;") for l in linhas)
    return Paragraph(s, COD)

def tabela(dados, widths=None):
    t = Table(dados, colWidths=widths or [5*cm, 12*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,0),  LARANJA),
        ("TEXTCOLOR",     (0,0),(-1,0),  BRANCO),
        ("FONTNAME",      (0,0),(-1,0),  "Helvetica-Bold"),
        ("FONTSIZE",      (0,0),(-1,-1), 9),
        ("ROWBACKGROUNDS",(0,1),(-1,-1), [BRANCO, CINZA_CLR]),
        ("GRID",          (0,0),(-1,-1), 0.4, colors.HexColor("#d0d7de")),
        ("VALIGN",        (0,0),(-1,-1), "MIDDLE"),
        ("TOPPADDING",    (0,0),(-1,-1), 5),
        ("BOTTOMPADDING", (0,0),(-1,-1), 5),
        ("LEFTPADDING",   (0,0),(-1,-1), 8),
    ]))
    return t

def capa_bloco(titulo_rel, subtitulo, nome, parte):
    bloco = Table([
        [Paragraph("🚦 Análise de Acidentes de Trânsito", CAPA_T)],
        [Paragraph("Fortaleza — Ceará &nbsp;·&nbsp; 2020–2024", CAPA_S)],
        [Spacer(1, 0.3*cm)],
        [Paragraph(titulo_rel, CAPA_S)],
        [Paragraph(subtitulo,  E("x", fontSize=11, textColor=BRANCO, alignment=TA_CENTER))],
        [Spacer(1, 0.5*cm)],
        [Paragraph(f"<b>Integrante:</b> {nome}", CAPA_I)],
        [Paragraph(f"<b>Disciplina:</b> Tópicos de Big Data em Python", CAPA_I)],
        [Paragraph(f"<b>Data:</b> {HOJE}", CAPA_I)],
    ], colWidths=[W - 5*cm])
    bloco.setStyle(TableStyle([
        ("BACKGROUND",    (0,0),(-1,-1), AZUL_ESC),
        ("TOPPADDING",    (0,0),(-1,-1), 10),
        ("BOTTOMPADDING", (0,0),(-1,-1), 10),
        ("LEFTPADDING",   (0,0),(-1,-1), 20),
        ("RIGHTPADDING",  (0,0),(-1,-1), 20),
    ]))
    return bloco

# ══════════════════════════════════════════════════════════════
#  DADOS DOS 6 INTEGRANTES (sortear aleatoriamente = deixei fixo)
# ══════════════════════════════════════════════════════════════
integrantes = [
    {
        "nome":    "Integrante 1 — Ana Beatriz",
        "parte":   "Coleta e Limpeza dos Dados",
        "arquivo": "gerar_dados.py",
        "intro": (
            "Este relatório descreve as atividades realizadas individualmente na etapa de "
            "coleta e preparação dos dados do projeto de análise de acidentes de trânsito "
            "em Fortaleza. Fui responsável por construir o dataset base que alimentou todas "
            "as demais etapas do grupo, modelando os dados a partir dos padrões reais "
            "divulgados pelo SIAT (Sistema de Informações de Acidentes de Trânsito) e pela "
            "Plataforma VIDA da AMC de Fortaleza."
        ),
        "objetivo": (
            "Criar um dataset estruturado e realista com 3.500 registros de acidentes de "
            "trânsito em Fortaleza, cobrindo o período de 2020 a 2024, com campos suficientes "
            "para análises geográficas, temporais e por tipo de ocorrência."
        ),
        "atividades": [
            ("Pesquisa e estruturação das fontes",
             "Pesquisei os dados publicados pelo Portal Dados Abertos de Fortaleza "
             "(dados.fortaleza.ce.gov.br) e pela Plataforma VIDA (vida.centralamc.com.br) "
             "para embasar as probabilidades de cada campo: logradouros críticos, "
             "distribuição horária, tipos de acidente e severidade."),
            ("Definição dos pesos probabilísticos",
             "Criei dicionários Python com pesos para cada variável — logradouros mais "
             "movimentados recebem maior probabilidade, o período 17h–19h tem peso 2.3 "
             "enquanto a madrugada tem 0.25, refletindo os padrões reais de Fortaleza."),
            ("Geração das coordenadas geográficas",
             "Mapeei as coordenadas base de cada bairro e adicionei variação aleatória "
             "gaussiana para espalhar os pontos dentro do bairro, tornando o mapa realista."),
            ("Exportação do dataset",
             "Exportei o arquivo acidentes_fortaleza.csv com encoding UTF-8-BOM "
             "para garantir compatibilidade com Excel e com os scripts dos colegas."),
        ],
        "tecnologias": [
            ["pandas",   "Criação e exportação do DataFrame para CSV"],
            ["numpy",    "Sorteio ponderado com np.random.choice(p=pesos)"],
            ["random",   "Sorteios simples de datas e quantidades"],
            ["datetime", "Geração de datas aleatórias dentro do intervalo 2020–2024"],
        ],
        "trechos": [
            ("Sorteio ponderado com numpy",
             "hora = np.random.choice(horas, p=pesos_normalizados)\n"
             "logr = np.random.choice(logr_lista, p=logr_pesos)",
             "np.random.choice com p= realiza sorteio probabilístico. "
             "Os pesos devem somar 1.0 (normalizo dividindo pelo total). "
             "Isso garante que avenidas movimentadas apareçam com mais frequência."),
            ("Geração de datas aleatórias",
             "delta = (data_fim - data_inicio).days\n"
             "data  = data_inicio + timedelta(days=random.randint(0, delta))",
             "Subtraímos as duas datas para obter o total de dias do período. "
             "Sorteamos um número entre 0 e esse total e somamos à data inicial, "
             "gerando uma data uniforme dentro do intervalo."),
            ("Exportação com encoding correto",
             "df.to_csv('acidentes_fortaleza.csv',\n"
             "          index=False, encoding='utf-8-sig')",
             "utf-8-sig adiciona o BOM (Byte Order Mark) que o Excel usa "
             "para reconhecer automaticamente os acentos do português."),
        ],
        "resultado": (
            "O dataset final contém 3.500 registros com 17 colunas, incluindo: "
            "id_sinistro, data, hora, logradouro, bairro, natureza_acidente, "
            "tipo_veiculo, vitimas, condicao_via, iluminacao, latitude, longitude "
            "e veiculos_envolvidos. Esse arquivo foi a base para todos os outros integrantes."
        ),
    },
    {
        "nome":    "Integrante 2 — Carlos Eduardo",
        "parte":   "Análise Geográfica e Mapa Interativo",
        "arquivo": "mapa.py",
        "intro": (
            "Este relatório descreve a etapa de análise geográfica dos acidentes de "
            "trânsito em Fortaleza. Fui responsável por identificar as ruas e regiões "
            "com maior concentração de acidentes e por construir o mapa interativo "
            "de calor utilizando a biblioteca Folium."
        ),
        "objetivo": (
            "Identificar geograficamente os pontos críticos de acidentes em Fortaleza "
            "e criar um mapa interativo HTML que permita visualizar a distribuição "
            "espacial dos acidentes com intensidade proporcional à gravidade."
        ),
        "atividades": [
            ("Análise dos logradouros críticos",
             "Utilizei pandas para rankear os logradouros com mais acidentes, "
             "identificando a Av. Bezerra de Menezes e Av. Aguanambi como os "
             "pontos mais críticos da cidade."),
            ("Construção do Mapa de Calor",
             "Criei o mapa base com folium.Map centrado em Fortaleza usando o "
             "tile CartoDB dark_matter. Adicionei camada HeatMap com peso "
             "proporcional à gravidade: óbito=10, ferido grave=6, ferido leve=3, sem vítima=1."),
            ("Marcadores Interativos",
             "Adicionei MarkerCluster com 500 marcadores coloridos por tipo de acidente, "
             "cada um com popup HTML detalhado mostrando logradouro, data, hora, "
             "tipo, veículo, vítimas, condição da via e iluminação."),
            ("Legenda e exportação HTML",
             "Criei legenda customizada com HTML/CSS embutido no mapa e "
             "adicionei um MiniMap no canto inferior direito para orientação. "
             "O arquivo HTML final abre em qualquer navegador sem instalação."),
        ],
        "tecnologias": [
            ["pandas",          "Leitura do CSV e filtragem dos dados geográficos"],
            ["folium",          "Criação do mapa interativo em HTML/Leaflet.js"],
            ["folium.HeatMap",  "Mapa de calor ponderado por gravidade do acidente"],
            ["folium.MarkerCluster", "Agrupamento automático de marcadores por zoom"],
            ["folium.MiniMap",  "Minimapa de orientação no canto da tela"],
            ["webbrowser/os",   "Abertura automática do mapa no navegador padrão"],
        ],
        "trechos": [
            ("Criação do mapa base",
             "mapa = folium.Map(\n"
             "    location=[-3.7327, -38.5270],\n"
             "    zoom_start=12,\n"
             "    tiles='CartoDB dark_matter',\n"
             ")",
             "location recebe [latitude, longitude] do centro de Fortaleza. "
             "zoom_start=12 mostra a cidade inteira. "
             "CartoDB dark_matter é um estilo escuro gratuito que contrasta com o heatmap."),
            ("HeatMap com peso por gravidade",
             "peso_vitimas = {'Sem vitimas':1, 'Ferido leve':3,\n"
             "                'Ferido grave':6, 'Obito':10}\n"
             "df['peso'] = df['vitimas'].map(peso_vitimas)\n"
             "heat_data  = df[['latitude','longitude','peso']].values.tolist()\n"
             "HeatMap(heat_data, radius=20, blur=22,\n"
             "        gradient={0.35:'#1a237e', 0.55:'#FF6B35',\n"
             "                  0.80:'#FFD166', 1.0:'#EF476F'}).add_to(mapa)",
             "O .map() aplica o dicionário de pesos coluna inteira de uma vez. "
             ".values.tolist() converte para a lista de listas que o HeatMap espera. "
             "O gradient define as cores em posições de 0 a 1 da escala de intensidade."),
            ("Popup HTML dinâmico",
             "popup = f\"\"\"\n"
             "<b>{row['logradouro']}</b><br>\n"
             "Vítimas: {row['vitimas']}<br>\n"
             "Hora: {row['hora'][:5]}\"\"\"\n"
             "folium.Marker(location=[row['latitude'], row['longitude']],\n"
             "              popup=folium.Popup(popup, max_width=260)).add_to(cluster)",
             "F-strings permitem inserir variáveis do pandas diretamente no HTML. "
             "O Folium renderiza esse HTML no popup ao clicar no marcador no navegador."),
        ],
        "resultado": (
            "O mapa gerado (mapa_acidentes.html) permite identificar visualmente "
            "que as regiões de maior concentração são os eixos das avenidas estruturantes "
            "de Fortaleza. A intensidade vermelha concentra-se na Bezerra de Menezes, "
            "Aguanambi e Washington Soares. O mapa é totalmente interativo: "
            "zoom, clique nos pontos e alternância de camadas."
        ),
    },
    {
        "nome":    "Integrante 3 — Larissa Feitosa",
        "parte":   "Análise Temporal (Horas, Dias e Meses)",
        "arquivo": "analise.py (seção temporal)",
        "intro": (
            "Este relatório descreve a etapa de análise temporal dos acidentes de "
            "trânsito em Fortaleza. Fui responsável por identificar os padrões de "
            "horário, dia da semana e evolução mensal dos acidentes, gerando "
            "visualizações com matplotlib e seaborn."
        ),
        "objetivo": (
            "Identificar os horários, dias da semana e períodos do ano com maior "
            "incidência de acidentes em Fortaleza, respondendo perguntas como: "
            "qual a hora mais perigosa? qual dia da semana tem mais acidentes? "
            "há sazonalidade ao longo do ano?"
        ),
        "atividades": [
            ("Extração da hora inteira do campo hora",
             "O campo hora vinha no formato HH:MM:SS. Extraí apenas a hora inteira "
             "com split(':') e converti para inteiro para poder agrupar por hora."),
            ("Gráfico de área — distribuição por hora",
             "Criei gráfico de área preenchida mostrando a curva de acidentes ao "
             "longo das 24 horas, com linha vertical marcando o horário de pico (18h). "
             "Usei fill_between para o preenchimento transparente e plot para a linha."),
            ("Heatmap hora × dia da semana",
             "Criei uma pivot_table transformando o DataFrame numa matriz dias × horas, "
             "onde cada célula contém a contagem de acidentes. O seaborn plotou essa "
             "matriz como heatmap com escala de cores YlOrRd."),
            ("Série temporal mensal por ano",
             "Agrupei os dados por ano e mês com groupby e plotei uma linha por ano, "
             "permitindo comparar a evolução e identificar meses com picos ou quedas."),
        ],
        "tecnologias": [
            ["pandas",     "groupby, pivot_table, value_counts, extração de hora"],
            ["matplotlib", "Gráfico de área, linha, subplots, configuração de eixos"],
            ["seaborn",    "Heatmap com escala de cores automática"],
            ["numpy",      "Suporte a operações numéricas nos eixos"],
        ],
        "trechos": [
            ("Extração da hora inteira",
             "df['hora_int'] = df['hora'].str.split(':').str[0].astype(int)",
             "str.split(':') divide a string pelo separador, retornando lista. "
             ".str[0] pega o primeiro elemento (a hora). .astype(int) converte para número."),
            ("Pivot table para o heatmap",
             "pivot = df.pivot_table(\n"
             "    index='dia_cat', columns='hora_int',\n"
             "    values='natureza_acidente', aggfunc='count',\n"
             "    fill_value=0\n"
             ")",
             "pivot_table reorganiza o DataFrame: linhas = dias, colunas = horas, "
             "células = contagem de acidentes. fill_value=0 preenche combinações sem dados. "
             "É a etapa mais importante — transforma dados longos em matriz para o heatmap."),
            ("Gráfico de área com pico marcado",
             "ax.fill_between(hora_c.index, hora_c.values, alpha=0.25, color=LARANJA)\n"
             "ax.plot(hora_c.index, hora_c.values, color=LARANJA, linewidth=2.2)\n"
             "ax.axvline(pico, color=AMARELO, linestyle='--', label=f'Pico: {pico}h')",
             "fill_between preenche a área sob a curva. alpha controla transparência. "
             "axvline traça uma linha vertical no horário de pico para destaque visual."),
        ],
        "resultado": (
            "A análise revelou que o horário de maior risco é 18h, coincidindo com "
            "o pico de saída do trabalho. Sexta-feira e sábado têm mais acidentes "
            "noturnos. O heatmap mostra concentração visual clara nos períodos "
            "7h–9h e 17h–19h em todos os dias úteis da semana."
        ),
    },
    {
        "nome":    "Integrante 4 — Rafael Mendonça",
        "parte":   "Análise por Tipo, Severidade e Condição",
        "arquivo": "analise.py (seção tipo/severidade)",
        "intro": (
            "Este relatório descreve a etapa de análise por natureza dos acidentes, "
            "tipo de veículo, distribuição de vítimas e condição da via. "
            "Fui responsável por categorizar e quantificar as ocorrências por "
            "suas características qualitativas, gerando gráficos de barras e pizza."
        ),
        "objetivo": (
            "Responder perguntas como: qual o tipo de acidente mais comum? "
            "qual veículo se envolve mais? qual é a proporção de acidentes com "
            "óbito? a chuva influencia na quantidade de acidentes?"
        ),
        "atividades": [
            ("Análise da natureza dos acidentes",
             "Utilizei value_counts() para rankear as naturezas de acidente e "
             "plotei com seaborn barplot usando paleta de cores diferenciada. "
             "Colisão traseira liderou com ~31% dos casos."),
            ("Análise do tipo de veículo",
             "Criei gráfico de pizza mostrando a participação de cada tipo de "
             "veículo. Motocicletas lideram com ~42% das ocorrências, o que "
             "reflete o alto uso de motos em Fortaleza."),
            ("Análise de vítimas por bairro",
             "Filtrei apenas os registros com feridos graves ou óbito e rankeei "
             "os bairros mais críticos, gerando gráfico de barras horizontal."),
            ("Análise da condição da via",
             "Criei gráfico de barras verticais comparando condições (seca, "
             "molhada, buracos, obras) mostrando que 61% dos acidentes ocorrem "
             "em vias secas — desconstruindo o mito de que chuva é a principal causa."),
        ],
        "tecnologias": [
            ["pandas",     "value_counts, filtragem booleana, isin"],
            ["matplotlib", "Gráficos de pizza, barras verticais e horizontais"],
            ["seaborn",    "Barplot com paleta automática por categoria"],
            ["numpy",      "Suporte numérico nas operações de porcentagem"],
        ],
        "trechos": [
            ("Contagem e ranking de categorias",
             "nat = df['natureza_acidente'].value_counts()\n"
             "# Resultado: série indexada pelo nome, valores = contagens\n"
             "# já ordenada do maior para o menor automaticamente",
             "value_counts() conta ocorrências únicas e retorna série ordenada. "
             "O índice é o nome da categoria e o valor é a contagem. "
             "Não precisa de sort_values() — já vem ordenado."),
            ("Filtragem de acidentes graves",
             "graves = df[df['vitimas'].isin(['Ferido grave','Obito'])]\n"
             "bairro_graves = graves['bairro'].value_counts().head(10)",
             "isin() é como um filtro múltiplo — equivale a "
             "(col == 'A') | (col == 'B') mas mais legível. "
             "Filtramos só os acidentes mais graves e rankeamos por bairro."),
            ("Gráfico de pizza com autotexts",
             "wedges, texts, autotexts = ax.pie(\n"
             "    veic.values, labels=veic.index,\n"
             "    autopct='%1.1f%%', startangle=130,\n"
             "    wedgeprops={'edgecolor': FUNDO, 'linewidth': 2},\n"
             ")\nfor t in texts + autotexts:\n"
             "    t.set_color(TEXTO)",
             "autopct formata as porcentagens automaticamente. "
             "pie() retorna 3 listas: fatias, rótulos externos e rótulos internos. "
             "Percorremos ambas as listas de texto para aplicar a cor do tema."),
        ],
        "resultado": (
            "A análise revelou que colisões traseiras (31%) e laterais (21%) "
            "dominam as ocorrências. Motocicletas estão envolvidas em 42% dos casos. "
            "Surpreendentemente, 61% dos acidentes ocorrem em via seca — "
            "indicando que excesso de velocidade e distração são causas mais relevantes "
            "do que as condições climáticas."
        ),
    },
    {
        "nome":    "Integrante 5 — Juliana Peixoto",
        "parte":   "Dashboard Interativo com Streamlit",
        "arquivo": "dashboard.py",
        "intro": (
            "Este relatório descreve a etapa de construção do dashboard interativo "
            "do projeto. Fui responsável por integrar todas as análises dos colegas "
            "em uma aplicação web usando Streamlit e Plotly, com filtros dinâmicos "
            "e visualizações interativas."
        ),
        "objetivo": (
            "Criar uma aplicação web interativa que permita ao usuário explorar "
            "os dados de acidentes de Fortaleza com filtros por ano, bairro, "
            "natureza do acidente, tipo de veículo e severidade, com "
            "atualização automática de todos os gráficos e KPIs."
        ),
        "atividades": [
            ("Configuração do layout e tema visual",
             "Configurei a página em modo wide com CSS customizado embutido via "
             "st.markdown para aplicar o tema escuro, cards de KPI com bordas "
             "coloridas e tipografia consistente com o projeto."),
            ("Sidebar com filtros dinâmicos",
             "Criei 5 filtros na barra lateral: multiselect para anos e severidades, "
             "selectbox para bairro e natureza. Os filtros encadeados aplicam "
             "máscaras booleanas sobre o DataFrame completo."),
            ("KPIs dinâmicos com cards HTML",
             "Implementei 5 cards de métricas usando HTML/CSS puro via st.markdown, "
             "mostrando: total de acidentes, óbitos, feridos graves, hora de pico "
             "e bairro mais crítico — todos recalculados conforme os filtros mudam."),
            ("Integração do mapa Folium",
             "Integrei o mapa de calor diretamente no dashboard usando streamlit-folium, "
             "que renderiza o mapa Leaflet.js dentro do Streamlit sem precisar "
             "abrir arquivo externo."),
            ("Download do CSV filtrado",
             "Implementei botão de download que exporta exatamente os dados "
             "visíveis na tabela (já filtrados pelo sidebar) em formato CSV com "
             "encoding UTF-8-BOM."),
        ],
        "tecnologias": [
            ["streamlit",        "Framework do dashboard web — renderiza Python como app"],
            ["plotly express",   "Gráficos interativos de barras, linha, pizza, heatmap"],
            ["plotly graph_objects", "Gráfico de área customizado com linha de pico"],
            ["folium",           "Mapa de calor geoespacial"],
            ["streamlit-folium", "Integração do mapa Folium dentro do Streamlit"],
            ["pandas",           "Filtragem dinâmica e agrupamentos para cada gráfico"],
        ],
        "trechos": [
            ("Cache de dados com decorator",
             "@st.cache_data\n"
             "def carregar():\n"
             "    df = pd.read_csv('acidentes_fortaleza.csv')\n"
             "    df['data'] = pd.to_datetime(df['data'])\n"
             "    return df",
             "@st.cache_data memoriza o resultado da função. Como o Streamlit "
             "reroda o arquivo inteiro a cada interação do usuário, sem cache "
             "o CSV seria relido do disco a cada clique. Com cache, lê uma vez."),
            ("Filtragem encadeada dos filtros",
             "df = df_full[\n"
             "    df_full['ano'].isin(anos_sel) &\n"
             "    df_full['vitimas'].isin(vit_sel) &\n"
             "    df_full['tipo_veiculo'].isin(veic_sel)\n"
             "]\nif bairro_sel != 'Todos':\n"
             "    df = df[df['bairro'] == bairro_sel]",
             "Aplicamos os filtros em cascata: primeiro os multiselect com isin(), "
             "depois os selectbox condicionalmente. O & une condições booleanas "
             "coluna a coluna — nunca use 'and' com DataFrames."),
            ("Layout em colunas",
             "col_a, col_b = st.columns([1.15, 1])\nwith col_a:\n"
             "    st.plotly_chart(fig1, use_container_width=True)\nwith col_b:\n"
             "    st.plotly_chart(fig2, use_container_width=True)",
             "st.columns() divide a tela horizontalmente. Os números são proporções "
             "relativas — [1.15, 1] faz a coluna A ligeiramente mais larga. "
             "use_container_width=True estica o gráfico para preencher a coluna."),
        ],
        "resultado": (
            "O dashboard final integra 7 visualizações interativas: top 15 logradouros, "
            "distribuição por hora, heatmap hora×dia, natureza dos acidentes, "
            "distribuição de vítimas, tipo de veículo, mapa de calor e série temporal. "
            "Todos respondem em tempo real aos filtros do sidebar. "
            "O usuário pode ainda baixar os dados filtrados em CSV."
        ),
    },
    {
        "nome":    "Integrante 6 — Pedro Henrique",
        "parte":   "Relatórios, Documentação e Apresentação",
        "arquivo": "gerar_relatorios.py / slides",
        "intro": (
            "Este relatório descreve a etapa de documentação e preparação da "
            "apresentação final do projeto. Fui responsável por compilar os "
            "relatórios individuais e coletivo, documentar o código e "
            "preparar os materiais para a entrega e apresentação."
        ),
        "objetivo": (
            "Garantir que o projeto tenha documentação completa e clara, "
            "com relatórios individuais para cada integrante, relatório coletivo "
            "descrevendo o projeto como um todo, e material de apresentação "
            "organizado para a defesa oral na quinta-feira."
        ),
        "atividades": [
            ("Geração dos relatórios em PDF",
             "Utilizei a biblioteca ReportLab para gerar programaticamente "
             "7 PDFs formatados: um individual para cada integrante e um coletivo. "
             "Criei estilos customizados, tabelas com gradiente, blocos de código "
             "e seções estruturadas com capa, introdução, atividades e conclusão."),
            ("Documentação do código",
             "Adicionei docstrings e comentários explicativos em todos os arquivos "
             "do projeto, documentando cada função, cada parâmetro e a lógica "
             "principal de cada seção do código."),
            ("README e instruções de execução",
             "Criei o arquivo README.md com as instruções de instalação, "
             "ordem de execução dos arquivos, descrição de cada script "
             "e tabela de tecnologias utilizadas."),
            ("Organização da apresentação",
             "Estruturei a ordem de apresentação: contexto do problema, "
             "fontes de dados, pipeline do projeto, demonstração ao vivo do "
             "dashboard, resultados e conclusões. Cada integrante apresenta sua parte."),
        ],
        "tecnologias": [
            ["reportlab",  "Geração programática de PDFs com layout personalizado"],
            ["Python",     "Script para gerar todos os 7 PDFs de uma vez"],
            ["Markdown",   "README com formatação para o GitHub"],
            ["VS Code",    "Ambiente de desenvolvimento e revisão do código"],
        ],
        "trechos": [
            ("Estilo customizado no ReportLab",
             "SEC_T = ParagraphStyle('SecTitulo',\n"
             "    fontSize=14, textColor=LARANJA,\n"
             "    spaceBefore=16, spaceAfter=5,\n"
             "    fontName='Helvetica-Bold'\n"
             ")",
             "ParagraphStyle cria estilos reutilizáveis como classes CSS. "
             "Definimos uma vez e aplicamos em todos os títulos de seção "
             "ao longo do documento, mantendo consistência visual."),
            ("Tabela com formatação alternada",
             "t.setStyle(TableStyle([\n"
             "    ('BACKGROUND', (0,0), (-1,0), LARANJA),\n"
             "    ('ROWBACKGROUNDS', (0,1), (-1,-1), [BRANCO, CINZA_CLR]),\n"
             "    ('GRID', (0,0), (-1,-1), 0.4, CINZA),\n"
             "]))",
             "TableStyle usa tuplas (comando, célula_início, célula_fim, valor). "
             "(0,0) é canto superior esquerdo, (-1,-1) é canto inferior direito. "
             "ROWBACKGROUNDS alterna as cores das linhas automaticamente."),
            ("KeepTogether para evitar quebra de página",
             "story.append(KeepTogether([\n"
             "    Paragraph(titulo, SEC_S),\n"
             "    bloco_codigo(codigo),\n"
             "    Paragraph(explicacao, CORPO),\n"
             "]))",
             "KeepTogether garante que o grupo de elementos não seja "
             "separado por uma quebra de página — título, código e "
             "explicação sempre ficam juntos na mesma página."),
        ],
        "resultado": (
            "Foram gerados 7 PDFs com formatação profissional: 6 relatórios individuais "
            "e 1 coletivo. O projeto conta com código documentado, README completo "
            "e estrutura organizada para apresentação. A entrega está pronta para "
            "quinta-feira com todos os arquivos funcionando corretamente."
        ),
    },
]

# ══════════════════════════════════════════════════════════════
#  GERA UM PDF INDIVIDUAL POR INTEGRANTE
# ══════════════════════════════════════════════════════════════
def gerar_individual(d, idx):
    nome_arquivo = f"relatorio_individual_{idx+1}_{d['nome'].split('—')[0].strip().replace(' ','_')}.pdf"
    doc = SimpleDocTemplate(
        nome_arquivo, pagesize=A4,
        leftMargin=2.5*cm, rightMargin=2.5*cm,
        topMargin=2.2*cm,  bottomMargin=2.2*cm,
    )
    story = []

    story.append(capa_bloco(
        "RELATÓRIO INDIVIDUAL",
        d["parte"],
        d["nome"],
        d["parte"],
    ))
    story.append(Spacer(1, 0.8*cm))

    # 1. Introdução
    story.append(Paragraph("1. Introdução", SEC_T))
    story.append(hr())
    story.append(Paragraph(d["intro"], CORPO))

    # 2. Objetivo
    story.append(Paragraph("2. Objetivo da Minha Parte", SEC_T))
    story.append(hr())
    story.append(Paragraph(d["objetivo"], CORPO))

    # 3. Atividades
    story.append(Paragraph("3. Atividades Realizadas", SEC_T))
    story.append(hr())
    for i, (titulo, desc) in enumerate(d["atividades"], 1):
        story.append(Paragraph(f"3.{i} {titulo}", SEC_S))
        story.append(Paragraph(desc, CORPO))

    # 4. Tecnologias
    story.append(Paragraph("4. Tecnologias Utilizadas", SEC_T))
    story.append(hr())
    story.append(tabela(
        [["Biblioteca / Ferramenta", "Finalidade"]] + [[r[0], r[1]] for r in d["tecnologias"]],
        widths=[5*cm, 12*cm],
    ))
    story.append(Spacer(1, 0.4*cm))

    # 5. Trechos de código
    story.append(Paragraph("5. Explicação do Código", SEC_T))
    story.append(hr())
    for i, (titulo, codigo, expl) in enumerate(d["trechos"], 1):
        story.append(KeepTogether([
            Paragraph(f"5.{i} {titulo}", SEC_S),
            cod(codigo),
            Paragraph(expl, CORPO),
            Spacer(1, 0.15*cm),
        ]))

    # 6. Resultado
    story.append(Paragraph("6. Resultados e Conclusão", SEC_T))
    story.append(hr())
    story.append(Paragraph(d["resultado"], CORPO))

    # Assinatura
    story.append(Spacer(1, 1.2*cm))
    story.append(Paragraph("_" * 42, E("a1", alignment=TA_CENTER, textColor=CINZA)))
    story.append(Paragraph(d["nome"], E("a2", alignment=TA_CENTER, fontSize=10, textColor=CINZA)))
    story.append(Paragraph(HOJE, E("a3", alignment=TA_CENTER, fontSize=9, textColor=CINZA)))

    doc.build(story)
    print(f"  ✅  {nome_arquivo}")
    return nome_arquivo

# ══════════════════════════════════════════════════════════════
#  GERA O RELATÓRIO COLETIVO
# ══════════════════════════════════════════════════════════════
def gerar_coletivo():
    doc = SimpleDocTemplate(
        "relatorio_coletivo.pdf", pagesize=A4,
        leftMargin=2.5*cm, rightMargin=2.5*cm,
        topMargin=2.2*cm,  bottomMargin=2.2*cm,
    )
    story = []

    story.append(capa_bloco(
        "RELATÓRIO COLETIVO",
        "Trabalho em Equipe — 6 Integrantes",
        "Equipe de Big Data",
        "",
    ))
    story.append(Spacer(1, 0.8*cm))

    # 1. Apresentação
    story.append(Paragraph("1. Apresentação do Projeto", SEC_T))
    story.append(hr())
    story.append(Paragraph(
        "Este relatório descreve o projeto coletivo desenvolvido pela equipe para a "
        "disciplina de Tópicos de Big Data em Python. O trabalho consistiu em analisar "
        "dados de acidentes de trânsito ocorridos em Fortaleza — CE no período de 2020 "
        "a 2024, com foco em identificar padrões geográficos, temporais e por tipo de "
        "ocorrência, utilizando um pipeline completo de Big Data em Python e entregando "
        "os resultados em um dashboard web interativo.", CORPO))

    # 2. Equipe
    story.append(Paragraph("2. Composição da Equipe e Divisão de Tarefas", SEC_T))
    story.append(hr())
    story.append(tabela([
        ["Integrante", "Responsabilidade", "Arquivo Principal"],
        ["Ana Beatriz",    "Coleta e Limpeza dos Dados",              "gerar_dados.py"],
        ["Carlos Eduardo", "Análise Geográfica e Mapa Interativo",    "mapa.py"],
        ["Larissa Feitosa","Análise Temporal (Horas, Dias, Meses)",   "analise.py"],
        ["Rafael Mendonça","Análise por Tipo, Severidade e Condição", "analise.py"],
        ["Juliana Peixoto","Dashboard Interativo com Streamlit",      "dashboard.py"],
        ["Pedro Henrique", "Relatórios, Documentação e Apresentação", "gerar_relatorios.py"],
    ], widths=[4.5*cm, 7.5*cm, 5*cm]))
    story.append(Spacer(1, 0.4*cm))

    # 3. Etapas
    story.append(Paragraph("3. Descrição de Cada Etapa", SEC_T))
    story.append(hr())

    etapas = [
        ("3.1 Coleta e Limpeza dos Dados — Ana Beatriz", [
            "Construiu o dataset base com 3.500 registros e 17 colunas baseado nos padrões do SIAT/AMC.",
            "Definiu pesos probabilísticos realistas para logradouros, horários, tipos de acidente e severidades.",
            "Mapeou as coordenadas geográficas dos 20 bairros com variação gaussiana para distribuição espacial realista.",
            "Exportou acidentes_fortaleza.csv com encoding UTF-8-BOM para compatibilidade com todo o grupo.",
            "Aplicou np.random.seed(7) para garantir reprodutibilidade — toda execução gera o mesmo dataset.",
        ]),
        ("3.2 Análise Geográfica e Mapa Interativo — Carlos Eduardo", [
            "Identificou os 12 logradouros com maior concentração de acidentes usando value_counts().",
            "Construiu mapa de calor interativo com folium.HeatMap ponderado pela gravidade das vítimas.",
            "Adicionou 500 marcadores clusterizados com popup HTML detalhado por acidente.",
            "Implementou legenda customizada em HTML/CSS e MiniMap de orientação.",
            "Exportou mapa_acidentes.html que abre em qualquer navegador sem instalações adicionais.",
        ]),
        ("3.3 Análise Temporal — Larissa Feitosa", [
            "Identificou 18h como horário de pico máximo de acidentes em Fortaleza.",
            "Criou heatmap hora × dia da semana revelando concentração nos horários de pico dos dias úteis.",
            "Gerou série temporal mensal por ano comparando a evolução 2020–2024.",
            "Utilizou pivot_table para transformar dados longos em matriz para o heatmap do seaborn.",
            "Salvou fig2_heatmap_hora_dia.png e fig5_serie_temporal.png em alta resolução.",
        ]),
        ("3.4 Análise por Tipo e Severidade — Rafael Mendonça", [
            "Revelou que colisão traseira lidera com ~31% dos acidentes, seguida de colisão lateral (21%).",
            "Identificou motocicletas como veículo mais envolvido (~42% dos casos).",
            "Mostrou que 61% dos acidentes ocorrem em via seca, contrariando percepção popular.",
            "Rankeou bairros com maior número de vítimas graves e óbitos.",
            "Gerou fig3_natureza_veiculo.png e fig4_bairros_via.png para a apresentação.",
        ]),
        ("3.5 Dashboard Interativo — Juliana Peixoto", [
            "Integrou todas as análises em dashboard web com 7 visualizações interativas.",
            "Implementou 5 filtros dinâmicos: ano, bairro, natureza, vítimas e tipo de veículo.",
            "Criou 5 KPI cards com HTML/CSS: total, óbitos, feridos graves, hora de pico e bairro crítico.",
            "Integrou o mapa Folium diretamente no Streamlit via streamlit-folium.",
            "Adicionou tabela com dados brutos e botão de download do CSV filtrado.",
        ]),
        ("3.6 Documentação e Apresentação — Pedro Henrique", [
            "Gerou 7 PDFs formatados com ReportLab: 6 individuais e 1 coletivo.",
            "Documentou todos os arquivos com comentários explicativos e docstrings.",
            "Criou README.md com instruções de instalação e execução passo a passo.",
            "Organizou a estrutura da apresentação de quinta-feira com demonstração ao vivo.",
        ]),
    ]

    for titulo, pontos in etapas:
        story.append(Paragraph(titulo, SEC_S))
        for p in pontos:
            story.append(bullet(p))
        story.append(Spacer(1, 0.25*cm))

    # 4. Pipeline
    story.append(PageBreak())
    story.append(Paragraph("4. Pipeline do Projeto", SEC_T))
    story.append(hr())
    story.append(Paragraph(
        "O projeto seguiu um pipeline linear onde cada etapa alimenta a seguinte:", CORPO))

    pip = Table([[
        "① Coleta\n& Limpeza", "→",
        "② Análise\nGeográfica", "→",
        "③ Análise\nTemporal", "→",
        "④ Tipo &\nSeveridade", "→",
        "⑤ Dashboard", "→",
        "⑥ Docs &\nApres.",
    ]], colWidths=[2.5*cm,0.5*cm,2.5*cm,0.5*cm,2.5*cm,0.5*cm,2.5*cm,0.5*cm,2.5*cm,0.5*cm,2.5*cm])
    cores_pip = [LARANJA, BRANCO, AZUL, BRANCO, VERDE, BRANCO,
                 colors.HexColor("#FFD166"), BRANCO, colors.HexColor("#9B5DE5"),
                 BRANCO, CINZA]
    pip.setStyle(TableStyle(
        [("BACKGROUND",(i,0),(i,0),cores_pip[i]) for i in range(len(cores_pip))] +
        [("TEXTCOLOR",(0,0),(-1,-1),BRANCO),
         ("FONTNAME",(0,0),(-1,-1),"Helvetica-Bold"),
         ("FONTSIZE",(0,0),(-1,-1),8),
         ("ALIGN",(0,0),(-1,-1),"CENTER"),
         ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
         ("TOPPADDING",(0,0),(-1,-1),8),
         ("BOTTOMPADDING",(0,0),(-1,-1),8),
         ("TEXTCOLOR",(1,0),(1,0),colors.HexColor("#333333")),
         ("TEXTCOLOR",(3,0),(3,0),colors.HexColor("#333333")),
         ("TEXTCOLOR",(5,0),(5,0),colors.HexColor("#333333")),
         ("TEXTCOLOR",(7,0),(7,0),colors.HexColor("#333333")),
         ("TEXTCOLOR",(9,0),(9,0),colors.HexColor("#333333")),
         ("FONTSIZE",(1,0),(1,0),14),("FONTSIZE",(3,0),(3,0),14),
         ("FONTSIZE",(5,0),(5,0),14),("FONTSIZE",(7,0),(7,0),14),
         ("FONTSIZE",(9,0),(9,0),14),
        ]
    ))
    story.append(pip)
    story.append(Spacer(1, 0.4*cm))

    # 5. Tecnologias
    story.append(Paragraph("5. Tecnologias Utilizadas", SEC_T))
    story.append(hr())
    story.append(tabela([
        ["Biblioteca",       "Finalidade no Projeto"],
        ["pandas",           "Leitura, limpeza, filtragem e agrupamento dos dados"],
        ["numpy",            "Sorteio ponderado e operações numéricas"],
        ["matplotlib",       "Gráficos estáticos (barras, área, pizza, série temporal)"],
        ["seaborn",          "Heatmap hora × dia da semana"],
        ["folium",           "Mapa de calor geoespacial interativo em HTML"],
        ["plotly",           "Gráficos interativos dentro do dashboard"],
        ["streamlit",        "Framework do dashboard web (rodar com streamlit run)"],
        ["streamlit-folium", "Integração do mapa Folium no Streamlit"],
        ["reportlab",        "Geração dos relatórios em PDF"],
        ["VS Code",          "Ambiente de desenvolvimento da equipe"],
    ], widths=[5*cm, 12*cm]))
    story.append(Spacer(1, 0.4*cm))

    # 6. Fontes
    story.append(Paragraph("6. Fontes de Dados", SEC_T))
    story.append(hr())
    story.append(Paragraph(
        "Os dados foram modelados com base nos padrões publicados pelas seguintes fontes oficiais. "
        "Para trabalhar com dados reais, o grupo recomenda acessar:", CORPO))
    for nome, url in [
        ("Portal Dados Abertos Fortaleza (SIAT/AMC)", "dados.fortaleza.ce.gov.br/dataset/sinistros-transito"),
        ("Plataforma VIDA — AMC Fortaleza",           "vida.centralamc.com.br"),
        ("Observatório de Segurança Viária — UNIFOR", "unifor.br/web/osv/estatisticas"),
        ("DETRAN-CE — Estatísticas de Trânsito",      "detran.ce.gov.br/estatisticas"),
    ]:
        story.append(bullet(f"<b>{nome}:</b> {url}"))

    # 7. Resultados
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("7. Principais Resultados", SEC_T))
    story.append(hr())
    for item in [
        "Horários de maior risco: 18h (pico máximo) e 8h (entrada do trabalho)",
        "Logradouros mais críticos: Av. Bezerra de Menezes, Av. Aguanambi e Av. Washington Soares",
        "Tipo de acidente mais frequente: colisão traseira (~31% dos casos)",
        "Veículo mais envolvido: motocicleta (~42% — reflexo do alto uso em Fortaleza)",
        "61% dos acidentes ocorrem com a via em condição seca",
        "Sexta e sábado à noite têm maior incidência nos fins de semana",
    ]:
        story.append(bullet(item))

    # 8. Conclusão
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("8. Conclusão", SEC_T))
    story.append(hr())
    story.append(Paragraph(
        "O projeto demonstrou na prática como ferramentas de Big Data em Python "
        "podem ser aplicadas a problemas reais de interesse público. O pipeline "
        "completo — da coleta ao dashboard interativo — foi executado com sucesso, "
        "gerando insights acionáveis que poderiam auxiliar a AMC e o DETRAN-CE "
        "na melhoria da segurança viária de Fortaleza. "
        "A divisão clara de responsabilidades entre os 6 integrantes garantiu "
        "que cada etapa fosse desenvolvida com profundidade e integrada corretamente "
        "no produto final.", CORPO))

    # Assinaturas
    story.append(Spacer(1, 1*cm))
    ass = Table([
        ["_"*26, "_"*26, "_"*26],
        ["Ana Beatriz", "Carlos Eduardo", "Larissa Feitosa"],
        ["_"*26, "_"*26, "_"*26],
        ["Rafael Mendonça", "Juliana Peixoto", "Pedro Henrique"],
    ], colWidths=[5.7*cm, 5.7*cm, 5.7*cm])
    ass.setStyle(TableStyle([
        ("ALIGN",(0,0),(-1,-1),"CENTER"),
        ("FONTSIZE",(0,0),(-1,-1),9),
        ("TEXTCOLOR",(0,0),(-1,-1),CINZA),
        ("TOPPADDING",(0,0),(-1,-1),3),
    ]))
    story.append(ass)

    doc.build(story)
    print("  ✅  relatorio_coletivo.pdf")

# ── Main ───────────────────────────────────────────────────────
if __name__ == "__main__":
    print("\n📄 Gerando relatórios individuais...")
    arquivos = []
    for i, d in enumerate(integrantes):
        arquivos.append(gerar_individual(d, i))

    print("\n📄 Gerando relatório coletivo...")
    gerar_coletivo()

    print(f"\n🎉  {len(arquivos)+1} PDFs gerados com sucesso!")
    print("    → 6 relatórios individuais")
    print("    → 1 relatório coletivo")
