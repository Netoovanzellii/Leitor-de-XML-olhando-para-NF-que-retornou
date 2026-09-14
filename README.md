# Leitor de XML — Notas Fiscais de Retorno

Aplicativo desktop (Tkinter) que lê em lote arquivos XML de NF-e de uma pasta, extrai os itens de cada nota e identifica qual nota fiscal de origem cada item referencia — útil para conciliar mercadoria que retornou (troca, devolução) com a nota que a originou.

## O que ele faz

- Varre uma pasta escolhida pelo usuário em busca de arquivos `.xml` de NF-e.
- Para cada nota, extrai produto, quantidade, CFOP e o texto de informação adicional do item.
- Faz parsing do texto adicional para detectar o número e a data da NF de origem (padrão `NF: 1234 de dd/mm/aa`).
- Classifica cada nota como `ENTRADA` ou `SAIDA` a partir da tag `tpNF`.
- Gera 3 planilhas Excel na pasta de saída: notas com conteúdo, notas sem itens e notas que deram erro no processamento.
- Interface simples com barra de progresso, rodando em thread separada para não travar a UI.

## Stack

- Python + Tkinter (interface)
- lxml (parsing do XML da NF-e)
- pandas (geração dos relatórios em Excel)
- PyInstaller (empacotamento em executável — ver `app.spec`)

## Rodando

```bash
pip install lxml pandas openpyxl
python app.py
```
