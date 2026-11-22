import string
import os
import glob

# DICIONARIO
dicionario = set()
with open('palavras.txt', 'r', encoding="utf8") as arquivoPalavras:
    for linha in arquivoPalavras:
        dicionario.add(linha.strip())
print("Dicionário carregado com", len(dicionario), "palavras.")

# DADOS A SEREM PROCESSADOS
caminho_pasta_principal = r"C:\Users\carla\OneDrive\Área de Trabalho\00 Sarney"

# Percorra cada pasta
for pasta in os.listdir(caminho_pasta_principal):
    if pasta in ['1985', '1986', '1987', '1988', '1989', '1990']:
        caminho = os.path.join(caminho_pasta_principal, pasta, '*.txt')
        arquivos = glob.glob(caminho, recursive=True)
        print("Encontrados", len(arquivos), "arquivos para processar.")

        for arquivo in arquivos:
            if os.path.isfile(arquivo):  # Verifica se é um arquivo
                print("Processando arquivo:", arquivo)
                with open(arquivo, 'r', encoding="ISO-8859-1") as f:
                    for linha in f:
                        texto = linha.translate(str.maketrans('', '', string.punctuation)).lower()
                        texto = texto.split(' ')
                        corrigido = []

                        for i, palavra in enumerate(texto):
                            concatena_direita = ''
                            concatena_esquerda = ''
                            if palavra not in dicionario:
                                print('A palavra', palavra, 'não está no dicionário')
                                if i == 0: # se é o primeiro elemento da lista, só pode concatenar à direita
                                    if i + 1 < len(texto):
                                        concatena_direita = palavra + texto[i + 1]
                                        print('Concatenado à direita', concatena_direita)
                                        if concatena_direita in dicionario:
                                            corrigido.append((concatena_direita, i, i+1)) # anota a posicao que precisa mudar
                                elif i == len(texto) - 1 :# se é o ultimo elemento da lista, só pode concatenar à esquerda
                                    concatena_esquerda = texto[i - 1] + palavra
                                    print('Concatenado à esquerda', concatena_esquerda)
                                    if concatena_esquerda in dicionario:
                                        corrigido.append((concatena_esquerda, i-1, i)) # anota a posicao que precisa mudar
                                else: # se nao é o ultimo nem o primeiro elemento da lista, pode concatenar aos dois lados
                                    concatena_direita = palavra + texto[i + 1]
                                    concatena_esquerda = texto[i - 1] + palavra
                                    print('Concatenado à direita', concatena_direita)
                                    print('Concatenado à esquerda', concatena_esquerda)
                                    if concatena_direita in dicionario:
                                        corrigido.append((concatena_direita, i, i+1)) # anota a posicao que precisa mudar
                                    elif concatena_esquerda in dicionario:
                                        corrigido.append((concatena_esquerda, i-1, i)) # anota a posicao que precisa mudar
                                print()

                        texto_corrigido = []
                        for i, palavra in enumerate(texto):
                            if any(i == indice_troca for _, indice_troca, _ in corrigido):
                                texto_corrigido.append(next(palavra_corrigida for palavra_corrigida, indice_troca, _ in corrigido if i == indice_troca))
                            elif not any(i == indice_deleta for _, _, indice_deleta in corrigido):
                                texto_corrigido.append(palavra)

                        # Escreve o texto corrigido de volta ao arquivo
                        with open(arquivo, 'w', encoding='utf8') as f:
                            f.write(' '.join(texto_corrigido))
                        print("Arquivo", arquivo, "corrigido.")
