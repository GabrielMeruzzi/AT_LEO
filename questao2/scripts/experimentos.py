import time
import tracemalloc

from kruskal import kruskal, ler_rede, montar_relatorio
from gerar_dados import CENARIOS

def somar_custo(selecionadas):
    total = 0
    for a, b, custo, restantes in selecionadas:
        total += custo
    return total

def medir_cenario(caminho):
    inicio = time.perf_counter()
    n, conexoes = ler_rede(caminho)
    selecionadas, grupos = kruskal(n, conexoes)
    tempo = time.perf_counter() - inicio

    tracemalloc.start()
    ler_rede(caminho)
    kruskal(n, conexoes)
    memoria = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return n, conexoes, selecionadas, tempo, memoria

def main():
    texto = ""
    for nome, _, _ in CENARIOS:
        print(f"Executando cenário {nome}...")
        n, conexoes, selecionadas, tempo, memoria = medir_cenario(f"dados/rede_{nome}.txt")
        texto += (f"Cenário {nome}\n"
                  f"Municípios: {n}\n"
                  f"Conexões disponíveis: {len(conexoes)}\n"
                  f"Tempo total: {tempo:.3f} s\n"
                  f"Memória (pico): {memoria / 1024 / 1024:.2f} MB\n"
                  f"Conexões selecionadas: {len(selecionadas)}\n"
                  f"Custo final: {somar_custo(selecionadas)}\n"
                  f"Conexões descartadas: {len(conexoes) - len(selecionadas)}\n\n")

    n, conexoes = ler_rede("dados/rede_desconectada.txt")
    selecionadas, grupos = kruskal(n, conexoes)
    texto += "Rede desconectada\n" + montar_relatorio(n, conexoes, selecionadas, grupos) + "\n"

    print(texto)
    with open("resultados/experimentos.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)

if __name__ == "__main__":
    main()
