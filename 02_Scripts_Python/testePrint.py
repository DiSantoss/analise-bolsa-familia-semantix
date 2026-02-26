import pandas as pd
import os

pasta = r'C:\Users\d96le\Desktop\Estudos\EBAC\Projeto Semantix\bases'
caminho_pop = os.path.join(pasta, "estimativa_dou_2021.xls")

# Diagnóstico do Excel do IBGE
print("--- DIAGNÓSTICO DA BASE DE POPULAÇÃO ---")
try:
    # 1. Testando leitura simples
    df_teste = pd.read_excel(caminho_pop)
    print("\nPrimeiras 5 linhas detectadas pelo Pandas:")
    print(df_teste.head(10))
    
    print("\nNomes das colunas reais:")
    print(df_teste.columns.tolist())
except Exception as e:
    print(f"Erro ao ler o arquivo: {e}")