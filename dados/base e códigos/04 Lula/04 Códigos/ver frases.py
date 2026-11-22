import os
from PyPDF2 import PdfReader

# Caminho para a pasta com os PDFs
pasta = r"C:\Users\carla\OneDrive\Área de Trabalho\Conserto PDF - Lula\04 Lula"

# Subpasta para ler
subpasta = '2008'

# Percorre todos os arquivos na subpasta
for arquivo in os.listdir(os.path.join(pasta, subpasta)):
    if arquivo.endswith('.pdf'):
        # Abre o arquivo PDF
        with open(os.path.join(pasta, subpasta, arquivo), 'rb') as f:
            leitor = PdfReader(f)
            texto = ''
            # Lê cada página do PDF
            for pagina in leitor.pages:
                texto += pagina.extract_text()
                
            # Imprime o texto extraído
            print(texto)
        # Para a iteração após ler o primeiro PDF
        break


