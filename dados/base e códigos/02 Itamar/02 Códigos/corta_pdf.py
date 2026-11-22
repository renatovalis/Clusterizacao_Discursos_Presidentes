import fitz  # PyMuPDF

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

            #porcentagem_remover = page.rect.height * 0.1

            # Pule a primeira página
            if i == 0:
                continue
            #if i != 0:
                #output_pdf.insert_pdf(input_pdf, from_page=page.number, to_page=page.number)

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

# Defina os caminhos dos arquivos de entrada e saída
input_pdf = r"C:\Users\carla\OneDrive\Área de Trabalho\testeItamar\10-05-1992.pdf"
output_pdf_cortado = r"C:\Users\carla\OneDrive\Área de Trabalho\testeItamar\10-05-1992_CORTADO.pdf"



# Chame a função
cortar_paginas(input_pdf, output_pdf_cortado)

print(f"O arquivo foi cortado e salvo como '{output_pdf_cortado}'.")
