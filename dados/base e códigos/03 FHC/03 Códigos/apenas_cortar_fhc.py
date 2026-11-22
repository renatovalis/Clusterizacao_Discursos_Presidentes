import fitz  # PyMuPDF
import os
import shutil

def cortar_paginas(input_file, output_file):
    """
    Corta as páginas para o novo tamanho desejado.
    """
    with fitz.open(input_file) as input_pdf:
        print(f"Processando {input_file}, que tem {len(input_pdf)} páginas.")
        output_pdf = fitz.open()
        for i, page in enumerate(input_pdf):
            print(f"Processando página {i}...")
            # Imprima as dimensões da página
            print(f"Dimensões da página {i}: {page.rect}")
            largura_pag = page.rect.width
            altura_pag = page.rect.height
            
             # Pule a primeira página
            if i == 0:
                continue

            # Defina as coordenadas do cropbox para a segunda página
            if i == 1:
                page.set_cropbox(fitz.Rect(0, 60, largura_pag , altura_pag ))

            # Defina as coordenadas do cropbox para a terceira e páginas subsequentes
            if i >= 2:
                page.set_cropbox(fitz.Rect(0, 60, largura_pag, altura_pag))

            # Imprima as dimensões da página
            print(f"Página cortada {i}: {page.rect}") 
           

            # Adicione a página ao novo PDF
            print("Adicionando página ao novo PDF.")
            output_pdf.insert_pdf(input_pdf, from_page=page.number, to_page=page.number)

        # Salve o novo PDF como um arquivo temporário
        print("Salvando o novo PDF.")
        output_pdf.save(output_file)
        # Feche o output_pdf
        output_pdf.close()

# Caminho para a pasta principal
caminho_pasta_principal = r"C:\Users\carla\OneDrive\Área de Trabalho\03 FHC"

# Lista de pastas para percorrer
pastas = ['1995', '1996', '1997', '1998', '1999', '2000', '2001', '2002']

# Percorra cada pasta
for pasta in pastas:
    # Percorra cada arquivo na pasta
    for arquivo in os.listdir(os.path.join(caminho_pasta_principal, pasta)):
        # Verifique se o arquivo é um PDF
        if arquivo.endswith('.pdf'):
            # Defina o caminho do arquivo de entrada
            input_pdf = os.path.join(caminho_pasta_principal, pasta, arquivo)
            # Defina o caminho do arquivo de saída temporário
            output_pdf_temp = os.path.join(caminho_pasta_principal, pasta, 'temp.pdf')

            # Chame a função
            cortar_paginas(input_pdf, output_pdf_temp)

            # Substitua o arquivo original pelo arquivo temporário
            shutil.move(output_pdf_temp, input_pdf)

            print(f"O arquivo foi cortado e salvo como '{input_pdf}'.")

