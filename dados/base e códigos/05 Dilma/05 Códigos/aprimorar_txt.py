import os
import re
import pdfplumber
import chardet

def limpar_texto(texto):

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
    # Substitui a expressão "~" por um espaço vazio
    texto = texto.replace('~', ' ')
    # Substitui o caractere "*" por um espaço vazio
    texto = texto.replace('*', ' ')
    # Substitui o caractere "* " por um espaço vazio
    texto = texto.replace('* ', ' ')
    # Remove a barra invertida "\"
    texto = texto.replace('\\', ' ')
    # Substitui "^ x x" por um espaço vazio
    texto = texto.replace('^ x x', ' ')
    return texto
 
def adicionar_barras(texto):
    # Remove espaços em branco no início do texto
    texto = texto.lstrip()
    # Verifica se os 8 primeiros caracteres são dígitos
    if texto[:8].isdigit():
        # Adiciona barras após o segundo e quarto caracteres
        texto = texto[:2] + '/' + texto[2:4] + '/' + texto[4:]
    return texto

def processar_txt(path):
    for root, dirs, files in os.walk(path):
        for dir in dirs:
            if dir == '2013':
                for file in os.listdir(os.path.join(root, dir)):
                    if file.endswith(".txt"):
                        txt_path = os.path.join(root, dir, file)
                        with open(txt_path, 'rb') as txt_file:
                            data = txt_file.read()
                            encoding = chardet.detect(data)['encoding']
                            if encoding is None:
                                print(f"Não foi possível determinar a codificação do arquivo '{txt_path}'. Pulando este arquivo.")
                                continue
                            texto = data.decode(encoding)
                            texto_limpo = limpar_texto(texto)
                            if texto_limpo:  # Verifica se texto_limpo não é None
                                print(f"Primeiros 8 caracteres antes de adicionar barras: {texto_limpo[:8]}")  # Imprime os primeiros 8 caracteres
                                texto_final = adicionar_barras(texto_limpo)
                                if not texto_final.strip():  # Verifica se texto_final é uma string vazia
                                    print("Texto sem modificações pois iria retornar como uma string vazia")
                                    texto_final = texto  # Salva o texto original
                            else:
                                texto_final = texto_limpo
                        texto_final = texto_final if texto_final else ''
                        with open(txt_path, 'w', encoding='utf-8') as txt_file:
                            txt_file.write(texto_final)
                        print(f"O TXT '{txt_path}' foi limpo e salvo.")

processar_txt(r"C:\Users\carla\Desktop\base limpa e códigos\05 Dilma\05 Discursos")
