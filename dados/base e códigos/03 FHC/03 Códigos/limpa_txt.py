import os
import re
import pdfplumber

def limpar_texto(texto):
    # Remove hifens no final das linhas e junta as palavras
    # Substitui o hífen seguido de espaço por uma string vazia
    texto = texto.replace('- ', '')
    texto = re.sub(r'-\s', '', texto)
    # Remove quebras de linha
    texto = re.sub(r'\n', ' ', texto)
    # Remove espaços duplos
    texto = re.sub(r'  ', ' ', texto)
    # Remove espaços triplos
    texto = re.sub(r'   ', ' ', texto)
    # Adiciona espaço à direita da pontuação, se necessário
    texto = re.sub(r'([.,;])(\w)', r'\1 \2', texto)
    # Substitui os caracteres "«" e "»" por espaços vazios
    texto = texto.replace('«', ' ').replace('»', ' ')
    # Substitui a expressão "B, " por um espaço vazio
    texto = texto.replace('B, ', ' ')
    # Substitui a expressão "~" por um espaço vazio
    texto = texto.replace('~', ' ')
    # Substitui o caractere "*" por um espaço vazio
    texto = texto.replace('*', ' ')
    # Substitui o caractere "* " por um espaço vazio
    texto = texto.replace('* ', ' ')
    # Remove a barra invertida "\"
    texto = texto.replace('\\', ' ')
    # Substitui "?" por um espaço vazio quando está isolado ou no início de uma palavra
    texto = re.sub(r'(\s\?|\?\w)', ' ', texto)
    # Substitui "^ x x" por um espaço vazio
    texto = texto.replace('^ x x', ' ')
    # Remove letras consoantes isoladas
    texto = re.sub(r'\b[b-df-hj-np-tv-zB-DF-HJ-NP-TV-Z]\b', ' ', texto)
    
    # Remove a frase "PRESIDENTE FERNANDO HENRIQUE CARDOSO" e os 4 caracteres anteriores
    texto = re.sub(r'.{4}PRESIDENTE FERNANDO HENRIQUE CARDOSO', '', texto)

    # Remove a frase "PRESIDENTE FERNAND-   HENRIQUE GARBOSO" e os 4 caracteres anteriores
    texto = re.sub(r'.{4}PRESIDENTE FERNAND-  HENRIQUE GARBOSO', '', texto)

    # Remove a frase "PRESIDENTE FERNAND HENRIQUE GARBOSO" e os 4 caracteres anteriores
    texto = re.sub(r'.{4}PRESIDENTE FERNAND HENRIQUE GARBOSO', '', texto)

    # Remove a frase "PRESIDENTE FERNAND-Q HENRIQUE GARBOSO" e os 4 caracteres anteriores
    texto = re.sub(r'.{4}PRESIDENTE FERNAND-Q HENRIQUE GARBOSO', '', texto)
    
    # Substitui a frase " PALAVRA DO PRESIDENTE" e os próximos 25 caracteres por uma string vazia
    texto = re.sub(r' PALAVRA DO PRESIDENTE.{25}', '', texto)

    # Substitui a frase "PALAVRA DO PRESIDENTE" e os próximos 25 caracteres por uma string vazia
    texto = re.sub(r'PALAVRA DO PRESIDENTE.{25}', '', texto)
    
    return texto if texto else ''

def processar_txt(path):
    for root, dirs, files in os.walk(path):
        for dir in dirs:
            if dir == '2002':  # Processa apenas a pasta '2002'
                for file in os.listdir(os.path.join(root, dir)):
                    if file.endswith(".txt"):
                        txt_path = os.path.join(root, dir, file)
                        with open(txt_path, 'r') as txt_file:
                            texto = txt_file.read()
                        texto = limpar_texto(texto)  # Limpa o texto
                        with open(txt_path, 'w') as txt_file:
                            txt_file.write(texto)
                        print(f"O TXT '{txt_path}' foi limpo e salvo.")

processar_txt(r"C:\Users\carla\OneDrive\Área de Trabalho\03 FHC")
