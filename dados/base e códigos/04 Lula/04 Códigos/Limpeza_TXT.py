import os
import re

# Caminho para a pasta com os textos
pasta = r"C:\Users\carla\OneDrive\Área de Trabalho\04 Lula\discursos"

# Frases para remover
frases_para_remover = [
  "Discurso do Presidente da República Presidência da Repúbl ica\nSecretaria de Imprensa e Divulgação",
    "Presidéncia da Republica",
    "Secretaria de Imprensa e Divulgacao",
    "Discurso do Presidente da Republica",
    "Presidência da República Secretaria de Imprensa e Divulgação Discurso do Presidente da República",
    "Visite o site da Secretaria: http://www.imprensa.planalto.gov.br",
    "Visite o site da Secretaria:",
    "Visite o site da Secretaria:",
    "Discurso do Presidente da República  Presidência da República\nSecretaria de Imprensa",
    "Visite o site da Secretaria:\nhttp://www.imprensa.planalto.gov.br",
    "Presidncia da Republica",
    "Secretaria de Imprensa e Divulgagao",
    "Discurso do Presidente da República",
    "Presidência da República",
    "Secretaria de Imprensa e Divulgação",
    "Secretaria de Imprensa e Divulgação ",
    "Discurso do Presidente da República Presidência da República Secretaria de Imprensa e Divulgação",
    "Secretaria de Imprensa ",
    "Secretaria de Imprensa",
    "/mcpro/lrj ",
    "/mcpro/lrj",
    "Secretaria de Imprensa e Porta-Voz",
    "Visite o site da SIP: http://www.info.planalto.gov.br",
    "http://www.imprensa.planalto.gov.br",
    "Secretaria de Imprensa",
    "($211A)",
    "Viste o site da Secretaria: http://www.imprensa.planalto.gov.br/",
    " e Porta-Voz ",
    " /mcpro/rsm/lrj ",
    "/mcpro/rsm/lrj",
    "/rss/cms/lrj/vpm",
    " ($211A) ",
    "e Porta-Voz",
    "e Porta-Voz "
]

# Percorre todas as subpastas na pasta
for subpasta in os.listdir(pasta):
    # Percorre todos os arquivos na subpasta
    for arquivo in os.listdir(os.path.join(pasta, subpasta)):
        if arquivo.endswith('.txt'):
            # Abre o arquivo de texto
            with open(os.path.join(pasta, subpasta, arquivo), 'r', encoding="utf-8") as txt_file:
                texto = txt_file.read()

            # Se a subpasta não for '2007', remove as frases indesejadas
            if subpasta != '2007':
                for frase in frases_para_remover:
                    texto = re.sub(frase, '', texto)  

            # Remove as datas no formato dd/mm/aaaa
            texto = re.sub(r'\b\d{1,2}/\d{1,2}/\d{4}\b', '', texto)

            # Sobrescreve o arquivo TXT com o texto modificado
            with open(os.path.join(pasta, subpasta, arquivo), 'w', encoding="utf-8") as txt_file:
                txt_file.write(texto)

print("Todos os arquivos TXT foram modificados com sucesso.")
