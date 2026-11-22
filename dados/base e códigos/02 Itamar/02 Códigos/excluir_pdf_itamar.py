import os
import glob
from PyPDF2 import PdfFileMerger

# Caminho do diretório
diretorio = r"C:\Users\carla\OneDrive\Área de Trabalho\02 Itamar"

# Anos para percorrer
anos = ["1992", "1993", "1994"]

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

