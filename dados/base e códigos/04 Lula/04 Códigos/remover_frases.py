import os
import fitz  # PyMuPDF
import re

# Caminho para a pasta com os PDFs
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
        if arquivo.endswith('.pdf'):
            # Abre o PDF
            with fitz.open(os.path.join(pasta, subpasta, arquivo)) as pdf_document:
                texto = ""
                for i, page in enumerate(pdf_document):
                    # Extrai o texto da página
                    extracted_text = page.get_text()
                    # Se for a primeira página, remove o número 1 isolado
                    if i == 0:
                        extracted_text = re.sub(r'\b1\b', '', extracted_text)
                    texto += extracted_text

                # Se a subpasta não for '2007', remove as frases indesejadas
                if subpasta != '2007':
                    for frase in frases_para_remover:
                        texto = re.sub(frase, '', texto)  
                    # Remove o número da página
                    for i in range(1, pdf_document.page_count + 1):  # Corrigido aqui
                        texto = re.sub(r'\b' + str(i) + r'\b', '', texto)  
                    # Remove as datas no formato dd/mm/aaaa
                    texto = re.sub(r'\b\d{1,2}/\d{1,2}/\d{4}\b', '', texto)

                # Cria um arquivo TXT com o mesmo nome do PDF
                with open(os.path.join(pasta, subpasta, arquivo.replace('.pdf', '.txt')), 'w', encoding="utf-8") as txt_file:
                    txt_file.write(texto)

print("Todos os arquivos PDF foram convertidos para TXT com sucesso.")
