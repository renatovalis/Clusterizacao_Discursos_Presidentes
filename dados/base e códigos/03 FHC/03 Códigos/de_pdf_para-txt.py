import os
import re
import pdfplumber

def limpar_texto(texto):
    # Remove hifens no final das linhas e junta as palavras
    #texto = re.sub(r'-\n', '', texto)
    # Remove quebras de linha
    #texto = re.sub(r'\n', ' ', texto)
    # Remove espaços duplos
    #texto = re.sub(r'  ', ' ', texto)
    # Adiciona espaço à direita da pontuação, se necessário
    ##texto = re.sub(r'([.,;])(\w)', r'\1 \2', texto)
    # Substitui os caracteres "«" e "»" por espaços vazios
    #texto = texto.replace('«', ' ').replace('»', ' ')
    # Substitui a expressão "B, " por um espaço vazio
    #texto = texto.replace('B, ', ' ')
    return texto if texto else ''

def convert_pdf_to_txt(path):
    for root, dirs, files in os.walk(path):
        for dir in dirs:
            if dir in ['1996', '1997', '1998', '1999', '2000', '2001', '2002']:
                for file in os.listdir(os.path.join(root, dir)):
                    if file.endswith(".pdf"):
                        pdf_path = os.path.join(root, dir, file)
                        with pdfplumber.open(pdf_path) as pdf:
                            text = ' '.join(page.extract_text() for page in pdf.pages)
                        text = limpar_texto(text)  # Limpa o texto extraído
                        txt_path = pdf_path.replace('.pdf', '.txt')
                        with open(txt_path, 'w') as txt_file:
                            txt_file.write(text)
                        os.remove(pdf_path)
                        print(f"O PDF '{pdf_path}' foi transformado em TXT e salvo como '{txt_path}'.")

convert_pdf_to_txt(r"C:\Users\carla\OneDrive\Área de Trabalho\03 FHC")