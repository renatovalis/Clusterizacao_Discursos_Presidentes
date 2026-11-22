import os
import re
import pdfplumber
import chardet

def limpar_texto(texto):

    # Remove hifens no final das linhas e junta as palavras
    # Substitui o hífen seguido de espaço por uma string vazia
    texto = texto.replace('- ', '')
    texto = re.sub(r'-\s', '', texto)
    # Remove quebras de linha
    texto = re.sub(r'\n', ' ', texto)
    # Remove espaços duplos, triplos etc.
    texto = re.sub(r'\s+', ' ', texto)
    # Remove a expressão "  , " (dois espaços seguidos e uma vírgula)
    texto = texto.replace('  , ', ' ')
    # Remove a expressão " , " (um espaço seguido de uma vírgula e outro espaço)
    texto = texto.replace(' , ', ' ')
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

    return texto if texto else ''

    
    
    return texto if texto else ''

def processar_txt(path):
    for root, dirs, files in os.walk(path):
        for dir in dirs:
            if dir == '2010':
                for file in os.listdir(os.path.join(root, dir)):
                    if file.endswith(".txt"):
                        txt_path = os.path.join(root, dir, file)
                        with open(txt_path, 'rb') as txt_file:
                            data = txt_file.read()
                            encoding = chardet.detect(data)['encoding']
                            texto = data.decode(encoding)
                            texto = limpar_texto(texto)
                        with open(txt_path, 'w', encoding='utf-8') as txt_file:
                            txt_file.write(texto)
                        print(f"O TXT '{txt_path}' foi limpo e salvo.")

processar_txt(r"C:\Users\carla\OneDrive\Área de Trabalho\04 Lula")