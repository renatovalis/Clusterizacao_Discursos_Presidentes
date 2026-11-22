import fitz  # PyMuPDF
import os
import shutil

def cortar_paginas(input_file, output_file):
    """
    Corta as páginas para o novo tamanho desejado.
    """
    with fitz.open(input_file) as input_pdf:
        output_pdf = fitz.open()
        for i, page in enumerate(input_pdf):
            # Imprima as dimensões da página
            print(f"Dimensões da página {i}: {page.rect}")
            largura_pag = page.rect.width
            corte_pag = page.rect

            # Pule a primeira página
            if i == 0:
                continue

            # Defina as coordenadas do cropbox para a segunda página
            if i == 1:
                page.set_cropbox(fitz.Rect(0, 0, largura_pag , 505 ))

            # Defina as coordenadas do cropbox para a terceira e páginas subsequentes
            if i >= 2:
                page.set_cropbox(fitz.Rect(0, 0, largura_pag, 505))

            # Imprima as dimensões da página
            print(f"Página cortada {i}: {page.rect}") 

            # Adicione a página ao novo PDF
            output_pdf.insert_pdf(input_pdf, from_page=page.number, to_page=page.number)

        # Salve o novo PDF com o mesmo nome
        output_pdf.save(output_file)

# Defina o caminho da pasta principal
caminho_pasta_principal = r"C:\Users\carla\OneDrive\Área de Trabalho\00 Sarney"

# Percorra cada pasta
for pasta in os.listdir(caminho_pasta_principal):
    # Verifique se a pasta é a subpasta "1985"
    if pasta == '1985':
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

