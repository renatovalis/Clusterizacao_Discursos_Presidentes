import fitz  # PyMuPDF
import os
import re

def limpar_texto(texto):
    # Remove hifens no final das linhas
    texto = re.sub(r'-\n', '', texto)
    # Remove quebras de linha
    texto = re.sub(r'\n', ' ', texto)
    # Remove espaços duplos
    texto = re.sub(r'  ', ' ', texto)
    # Adiciona espaço à direita da pontuação, se necessário
    texto = re.sub(r'([.,;])(\w)', r'\1 \2', texto)
    return texto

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
            #altura_pag = page.rect.height
            corte_pag = page.rect

            porcentagem_remover = page.rect.height * 0.1

            # Pule a primeira página
            if i == 0:
                continue

            # Defina as coordenadas do cropbox para a segunda página
            #if i == 1:
                #page.set_cropbox(fitz.Rect(0, 250, largura_pag , altura_pag ))

            # Defina as coordenadas do cropbox para a terceira e páginas subsequentes
            if i >= 2:
                page.set_cropbox(fitz.Rect(0, 0, largura_pag, 520))

            # Imprima as dimensões da página
            print(f"Página cortada {i}: {page.rect}") 

            # Adicione a página ao novo PDF
            output_pdf.insert_pdf(input_pdf, from_page=page.number, to_page=page.number)

        # Salve o novo PDF com o mesmo nome
        output_pdf.save(output_file)

        # Extraia o texto do PDF cortado e salve-o como TXT
        texto = ""
        for page in output_pdf:
            texto += page.get_text()
        
        # Limpa o texto extraído
        texto = limpar_texto(texto)

        with open(input_file.replace('.pdf', '.txt'), 'w') as f:
            f.write(texto)

        # Delete the cropped PDF file
        os.remove(output_file)

# Defina o caminho para a pasta principal
pasta_principal = r"C:\Users\carla\OneDrive\Área de Trabalho\testeItamar\02 Itamar"

# Percorra todas as subpastas na pasta principal
for subpasta in os.listdir(pasta_principal):
    # Percorra todos os arquivos na subpasta
    for arquivo in os.listdir(os.path.join(pasta_principal, subpasta)):
        if arquivo.endswith('.pdf'):
            # Defina os caminhos dos arquivos de entrada e saída
            input_pdf = os.path.join(pasta_principal, subpasta, arquivo)
            output_pdf_cortado = os.path.join(pasta_principal, subpasta, arquivo.replace('.pdf', '_cortado.pdf'))

            # Chame a função
            cortar_paginas(input_pdf, output_pdf_cortado)

            print(f"O arquivo {arquivo} foi cortado e o texto foi extraído e salvo como '{input_pdf.replace('.pdf', '.txt')}'. O arquivo PDF cortado foi excluído.")
