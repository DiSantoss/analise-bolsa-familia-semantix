import pandas as pd
import os
import unicodedata

# --- 1. CONFIGURAÇÕES DE CAMINHO ---
pasta_origem = r'C:\Users\d96le\Desktop\Estudos\EBAC\Projeto Semantix\bases'
arquivos_pagamento = [
    "202101_BolsaFamilia_Pagamentos.csv",
    "202106_BolsaFamilia_Pagamentos.csv",
    "202111_BolsaFamilia_Pagamentos.csv"
]

# Função para remover acentos (garante o cruzamento das tabelas)
def normalizar_texto(texto):
    if not isinstance(texto, str): return str(texto)
    texto = texto.upper().strip()
    return "".join(c for c in unicodedata.normalize('NFD', texto) if unicodedata.category(c) != 'Mn')

lista_resumos = []

print("--- ETAPA 1: Processando Pagamentos ---")
for arquivo in arquivos_pagamento:
    caminho = os.path.join(pasta_origem, arquivo)
    if not os.path.exists(caminho): continue
    
    print(f"Lendo {arquivo}...")
    # Lendo em blocos para não travar o PC
    chunks = pd.read_csv(caminho, sep=';', encoding='iso-8859-1', chunksize=300000,
                         usecols=['MÊS REFERÊNCIA', 'UF', 'NOME MUNICÍPIO', 'VALOR PARCELA'])
    
    for chunk in chunks:
        # Ajusta valor monetário
        chunk['VALOR PARCELA'] = chunk['VALOR PARCELA'].str.replace(',', '.').astype(float)
        # Agrupa para reduzir volume
        resumo = chunk.groupby(['MÊS REFERÊNCIA', 'UF', 'NOME MUNICÍPIO']).sum(numeric_only=True).reset_index()
        lista_resumos.append(resumo)

df_pagamentos = pd.concat(lista_resumos).groupby(['MÊS REFERÊNCIA', 'UF', 'NOME MUNICÍPIO']).sum().reset_index()
df_pagamentos['MUN_JOIN'] = df_pagamentos['NOME MUNICÍPIO'].apply(normalizar_texto)

print("--- ETAPA 2: Carregando Apoio (Geo e População) ---")
# Tabela de Regiões
caminho_geo = os.path.join(pasta_origem, "Lista_Municipios_com_IBGE_Brasil_Versao_CSV.csv")
df_geo = pd.read_csv(caminho_geo, sep=';', encoding='iso-8859-1')
df_geo['MUN_JOIN'] = df_geo['Município'].apply(normalizar_texto)
df_geo['UF'] = df_geo['UF'].str.strip().str.upper()

# Tabela de População (Aba de Municípios)
caminho_pop = os.path.join(pasta_origem, "estimativa_dou_2021.xls")
df_pop = pd.read_excel(caminho_pop, sheet_name='Municípios', skiprows=1)
df_pop.columns = ['UF_SIGLA', 'COD_UF', 'COD_MUN', 'MUN_NOME', 'POPULACAO_FINAL']
df_pop['MUN_JOIN'] = df_pop['MUN_NOME'].apply(normalizar_texto)
df_pop['UF_SIGLA'] = df_pop['UF_SIGLA'].str.strip().str.upper()
df_pop_unique = df_pop.drop_duplicates(subset=['MUN_JOIN', 'UF_SIGLA']).copy()

print("--- ETAPA 3: Modelagem (Cruzamento) ---")
# Une Pagamentos com Geografia
df_modelado = pd.merge(df_pagamentos, df_geo[['UF', 'MUN_JOIN', 'Região', 'Porte', 'IBGE']], 
                       on=['MUN_JOIN', 'UF'], how='left')

# Une com População
df_final = pd.merge(df_modelado, df_pop_unique[['MUN_JOIN', 'UF_SIGLA', 'POPULACAO_FINAL']], 
                    left_on=['MUN_JOIN', 'UF'], right_on=['MUN_JOIN', 'UF_SIGLA'], how='left')

print("--- ETAPA 4: Exportação (Padrão Looker com VÍRGULA) ---")
df_final['POPULACAO_FINAL'] = pd.to_numeric(df_final['POPULACAO_FINAL'], errors='coerce')
df_exportar = df_final.drop(columns=['MUN_JOIN', 'UF_SIGLA'])

# SALVANDO COM VÍRGULA (,) PARA O LOOKER RECONHECER AS COLUNAS
caminho_saida = os.path.join(pasta_origem, "BASE_FINAL_PARA_LOOKER.csv")
df_exportar.to_csv(caminho_saida, index=False, sep=',', encoding='utf-8')

print(f"\n✔ PROCESSO CONCLUÍDO!")
print(f"Arquivo gerado: {caminho_saida}")