import os
import re
import pandas as pd
from lxml import etree

def limpar(texto):
    if texto is None:
        return ""
    return re.sub(r"\s+", " ", texto).strip()

def extrair_nf_origem(info):
    if not info:
        return "", ""
    m = re.search(r"NF:\s*(\d+)\s*de\s*(\d{2}/\d{2}/\d{2})", info)
    if m:
        return m.group(1), m.group(2)
    return "", ""

def processar_xmls(pasta_xml, pasta_saida, callback_progresso=None):
    com_conteudo = []
    vazios = []
    erros = []

    arquivos = [a for a in os.listdir(pasta_xml) if a.lower().endswith(".xml")]
    total = len(arquivos)

    for i, arquivo in enumerate(arquivos, start=1):
        caminho = os.path.join(pasta_xml, arquivo)

        try:
            tree = etree.parse(caminho)
            root = tree.getroot()
            ns = {"nfe": root.nsmap.get(None)}

            nf = root.findtext(".//nfe:nNF", namespaces=ns)
            tipo = "SAIDA" if root.findtext(".//nfe:tpNF", namespaces=ns) == "1" else "ENTRADA"

            itens = root.findall(".//nfe:det", namespaces=ns)

            if not itens:
                vazios.append({
                    "Arquivo_XML": arquivo,
                    "NF": nf,
                    "Motivo": "XML sem itens"
                })
                continue

            for item in itens:
                prod = item.find("nfe:prod", ns)

                info_ad = limpar(item.findtext("nfe:infAdProd", namespaces=ns))
                nf_origem, data_origem = extrair_nf_origem(info_ad)

                com_conteudo.append({
                    "Arquivo_XML": arquivo,
                    "NF": nf,
                    "Tipo": tipo,
                    "Produto": limpar(prod.findtext("nfe:xProd", namespaces=ns)),
                    "Quantidade": prod.findtext("nfe:qCom", namespaces=ns),
                    "CFOP": prod.findtext("nfe:CFOP", namespaces=ns),
                    "Info_Adicional": info_ad,
                    "NF_Origem_Detectada": nf_origem,
                    "Data_NF_Origem": data_origem
                })

        except Exception as e:
            erros.append({
                "Arquivo_XML": arquivo,
                "Erro": str(e)
            })

        if callback_progresso:
            callback_progresso(i, total)

    os.makedirs(pasta_saida, exist_ok=True)

    if com_conteudo:
        pd.DataFrame(com_conteudo).to_excel(
            os.path.join(pasta_saida, "xmls_com_conteudo.xlsx"), index=False
        )

    if vazios:
        pd.DataFrame(vazios).to_excel(
            os.path.join(pasta_saida, "xmls_vazios.xlsx"), index=False
        )

    if erros:
        pd.DataFrame(erros).to_excel(
            os.path.join(pasta_saida, "xmls_com_erro.xlsx"), index=False
        )
