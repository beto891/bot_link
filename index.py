import pandas as pd
import webbrowser
import time

# Caminho para o arquivo Excel
# Opção 2: com barras normais
caminho_arquivo = 'C:/Users/BETIN/OneDrive/Área de Trabalho/bot/bot_excel.xlsx'

# Nome da coluna que contém os links
coluna_links = 'URL'  # Altere para o nome exato da coluna na sua planilha

# Tempo de espera entre cada abertura (em segundos)
intervalo = 2

# Lê a planilha
df = pd.read_excel(caminho_arquivo)

# Verifica se a coluna existe
if coluna_links not in df.columns:
    print(f"Coluna '{coluna_links}' não encontrada na planilha.")
else:
    for link in df[coluna_links].dropna():
        print(f"Abrindo: {link}")
        webbrowser.open(link)
        time.sleep(intervalo)