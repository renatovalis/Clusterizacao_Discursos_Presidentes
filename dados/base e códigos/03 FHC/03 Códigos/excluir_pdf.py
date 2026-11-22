import os
import glob

# Caminho do diretório
diretorio = r"C:\Users\carla\OneDrive\Área de Trabalho\03 FHC"

# Anos para percorrer
anos = ["1995", "1996", "1997", "1998", "1999", "2000", "2001", "2002"]

for ano in anos:
    # Construir o caminho da subpasta
    subpasta = os.path.join(diretorio, ano)
    
    # Verificar se a subpasta existe
    if os.path.exists(subpasta):
        # Encontrar todos os arquivos .txt na subpasta
        arquivos_txt = glob.glob(subpasta + "\\*.txt")
        
        # Excluir cada arquivo .txt encontrado
        for arquivo in arquivos_txt:
            os.remove(arquivo)
            print(f"Arquivo {arquivo} excluído com sucesso.")
    else:
        print(f"A subpasta {subpasta} não existe.")
