import json
import sys

from union_find import criar_grupos, encontrar, unir

# Lê os parâmetros do arquivo config.json:
#   rede      - arquivo de entrada: primeira linha "N M" e depois M linhas "A B C"
#   historico - arquivo onde é gravada a evolução dos grupos a cada conexão escolhida
def ler_configuracao():
    with open("config.json", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def ler_rede(caminho):
    conexoes = []
    with open(caminho, encoding="utf-8-sig") as arquivo:
        n = int(arquivo.readline().split()[0])
        for linha in arquivo:
            partes = linha.split()
            if partes:
                conexoes.append((int(partes[2]), int(partes[0]), int(partes[1])))
    return n, conexoes

def kruskal(n, conexoes):
    grupos = criar_grupos(n)
    selecionadas = []
    for custo, a, b in sorted(conexoes):
        if unir(grupos, a, b):
            selecionadas.append((a, b, custo, grupos["quantidade"]))
            if grupos["quantidade"] == 1:
                break
    return selecionadas, grupos

def listar_grupos(grupos, n):
    por_raiz = {}
    for municipio in range(1, n + 1):
        raiz = encontrar(grupos, municipio)
        if raiz not in por_raiz:
            por_raiz[raiz] = []
        por_raiz[raiz].append(str(municipio))
    return list(por_raiz.values())

def montar_relatorio(n, conexoes, selecionadas, grupos):
    linhas = ["=== CONECTA BRASIL ===", "", f"Municípios analisados: {n}",
              f"Conexões disponíveis: {len(conexoes)}", "", "Conexões selecionadas:", ""]
    custo_total = 0
    for a, b, custo, restantes in selecionadas:
        linhas.append(f"{a} - {b} | Custo: {custo}")
        custo_total += custo
    linhas += ["", "----------------------------", "",
               f"Total de conexões: {len(selecionadas)}", f"Custo total: {custo_total}", ""]

    if grupos["quantidade"] == 1:
        custo_todas = 0
        for custo, a, b in conexoes:
            custo_todas += custo
        economia = custo_todas - custo_total
        percentual = 0
        if custo_todas > 0:
            percentual = economia / custo_todas * 100
        linhas += [f"Custo de todas as conexões: {custo_todas}", f"Economia obtida: {economia}",
                   f"Economia percentual: {percentual:.2f}%".replace(".", ","), "",
                   "Situação: REDE COMPLETAMENTE CONECTADA"]
    else:
        isolados = listar_grupos(grupos, n)
        linhas += ["Situação: PROJETO INVIÁVEL", f"Grupos isolados: {len(isolados)}"]
        numero = 1
        for grupo in isolados:
            linhas.append(f"Grupo {numero}: {', '.join(grupo)}")
            numero += 1
    return "\n".join(linhas)

def gravar_historico(caminho, selecionadas):
    blocos = []
    for a, b, custo, restantes in selecionadas:
        blocos.append(f"Conexão: {a} - {b}\nCusto: {custo}\nGrupos independentes restantes: {restantes}\n")
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(blocos))

def consultar(config, a, b):
    n, conexoes = ler_rede(config["rede"])
    if not 1 <= a <= n or not 1 <= b <= n:
        sys.exit(f"Os municípios vão de 1 até {n}")
    selecionadas, grupos = kruskal(n, conexoes)
    if encontrar(grupos, a) == encontrar(grupos, b):
        print(f"Municípios {a} e {b}: CONECTADOS")
    else:
        print(f"Municípios {a} e {b}: NÃO CONECTADOS")

def main():
    config = ler_configuracao()
    if len(sys.argv) == 3:
        consultar(config, int(sys.argv[1]), int(sys.argv[2]))
        return

    n, conexoes = ler_rede(config["rede"])
    selecionadas, grupos = kruskal(n, conexoes)
    print(montar_relatorio(n, conexoes, selecionadas, grupos))
    gravar_historico(config["historico"], selecionadas)

if __name__ == "__main__":
    main()
