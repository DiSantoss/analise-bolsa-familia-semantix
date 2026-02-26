import pandas as pd
import os

pasta = r'C:\Users\d96le\Desktop\Estudos\EBAC\Projeto Semantix\bases'

def checar(nome_arquivo, tipo='csv'):
    caminho = os.path.join(pasta, nome_arquivo)
    print(f"\n--- Verificando: {nome_arquivo} ---")
    try:
        if tipo == 'csv':
            # Lendo apenas a primeira linha
            df = pd.read_csv(caminho, sep=';', encoding='iso-8859-1', nrows=1)
        else:
            # Lendo apenas o cabeçalho do Excel
            df = pd.read_excel(caminho, nrows=1)
        print("Colunas encontradas:")
        print(df.columns.tolist())
    except Exception as e:
        print(f"Erro ao ler {nome_arquivo}: {e}")

# Lista de arquivos para checar
checar("202101_BolsaFamilia_Pagamentos.csv")
checar("Lista_Municipios_com_IBGE_Brasil_Versao_CSV.csv")
checar("estimativa_dou_2021.xls", tipo='excel')