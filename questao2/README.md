# Questão 2 - Operação Conecta Brasil

Só precisa do Python 3. Não tem nada pra instalar.

Abre o terminal dentro da pasta questao2 e roda os comandos daqui.

## Rodar o programa

python scripts/kruskal.py

Lê o dados/rede.txt (o exemplo do enunciado), mostra o resultado na tela e grava a evolução dos grupos no resultados/historico.txt.

Pra consultar se dois municípios ficaram conectados:

python scripts/kruskal.py 1 7

## Gerar as redes de teste

python scripts/gerar_dados.py

Cria no dados/ as redes A (100 municípios e 500 conexões), B (5.000 e 25.000), C (50.000 e 250.000) e uma rede desconectada.

## Rodar os experimentos

python scripts/experimentos.py

Os resultados ficam no resultados/experimentos.txt.

## Rodar os testes

python scripts/testes.py

## Usar outro arquivo

É só mudar o config.json:

- rede: caminho do arquivo de entrada
- historico: onde gravar o histórico

O relatório técnico tá no RELATORIO.pdf.
