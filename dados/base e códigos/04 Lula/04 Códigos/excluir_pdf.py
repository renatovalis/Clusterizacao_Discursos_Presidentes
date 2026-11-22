import os
import glob
from PyPDF2 import PdfFileMerger

# Caminho do diretório
diretorio = r"C:\Users\carla\OneDrive\Área de Trabalho\04 Lula"

# Anos para percorrer
anos = ["2007"]

for ano in anos:
    # Construir o caminho da subpasta
    subpasta = os.path.join(diretorio, ano)
    
    # Verificar se a subpasta existe
    if os.path.exists(subpasta):
        # Encontrar todos os arquivos .pdf na subpasta
        arquivos_pdf = glob.glob(subpasta + "\\*.pdf")
        
        # Excluir cada arquivo PDF encontrado
        for arquivo in arquivos_pdf:
            os.remove(arquivo)
            print(f"Arquivo {arquivo} excluído com sucesso.")
    else:
        print(f"A subpasta {subpasta} não existe.")

