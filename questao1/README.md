# Questão 1 - Operação Sentinela

Só precisa do Python 3. Não tem nada pra instalar.

Abre o terminal dentro da pasta questao1 e roda os comandos daqui.

## Gerar os dados de teste

python scripts/gerar_dados.py

Cria o dados/historico.txt (2 milhões de IDs) e o dados/consultas.txt (500 mil consultas).

## Rodar o programa

python scripts/sentinela.py

A classificação de cada ID vai pro resultados/resultado.txt e o relatório pro resultados/relatorio.txt.

Pra consultar um ID só:

python scripts/sentinela.py USR-8F31A92C

## Rodar os experimentos (taxas de 5%, 1% e 0,1%)

python scripts/experimentos.py

Os resultados ficam no resultados/experimentos.txt.

## Usar outros arquivos

É só mudar o config.json:

- historico: caminho do arquivo com os IDs conhecidos
- consultas: caminho do arquivo com os IDs pra consultar
- n: quantas linhas tem o histórico
- taxa: taxa de falso positivo em porcentagem (1 = 1%)

O relatório técnico tá em docs/RELATORIO.pdf.
