import os
import re

ultimo_numero = None

def remover_numeros_sequenciais(texto, primeiro_numero, ultimo_numero_definido):
    global ultimo_numero
    numeros_removidos = []
    for numero in range(primeiro_numero, ultimo_numero_definido + 1):
        padrao = str(numero)
        # Verifica se o número está no início de uma linha e é seguido por um espaço em branco
        if re.search(r'^' + padrao + r' ', texto, re.MULTILINE):
            if ultimo_numero is None or numero == ultimo_numero + 1:
                # Remove o número e o espaço em branco seguinte
                texto = re.sub(r'^' + padrao + r' ', '', texto, flags=re.MULTILINE)
                ultimo_numero = numero
                numeros_removidos.append(numero)
        # Verifica se o número está sozinho em uma linha
        elif re.search(r'^' + padrao + r'$', texto, re.MULTILINE):
            if ultimo_numero is None or numero == ultimo_numero + 1:
                # Remove o número e a quebra de linha
                texto = re.sub(r'^' + padrao + r'\n?', '', texto, flags=re.MULTILINE)
                ultimo_numero = numero
                numeros_removidos.append(numero)
    return texto, numeros_removidos

def ordenar_arquivos(nome_arquivo):
    match = re.match(r"(\d{2}-\d{2}-\d{4})( \((\d+)\))?", nome_arquivo)
    if match:
        data, _, numero = match.groups()
        return (data, int(numero) if numero else 0)
    else:
        return (nome_arquivo, 0)

def processar_txt(path):
    global ultimo_numero
    for root, dirs, files in os.walk(path):
        for dir in dirs:
            if dir == '1988':  # Processa apenas a pasta '1985'
                for file in sorted(os.listdir(os.path.join(root, dir)), key=ordenar_arquivos):
                    if file.endswith(".txt"):
                        txt_path = os.path.join(root, dir, file)
                        with open(txt_path, 'r') as txt_file:
                            texto = txt_file.read()
                        texto, numeros_removidos = remover_numeros_sequenciais(texto, 596, 608)  # Remove números sequenciais
                        with open(txt_path, 'w') as txt_file:
                            txt_file.write(texto)
                        print(f"O TXT '{txt_path}' foi processado. Números removidos: {numeros_removidos}")
                ultimo_numero = None  # Reseta a variável global para o próximo diretório

processar_txt(r"C:\Users\carla\OneDrive\Área de Trabalho\00 Sarney")








