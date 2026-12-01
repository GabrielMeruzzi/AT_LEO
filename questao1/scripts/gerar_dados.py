import random
from sentinela import ler_configuracao

def salvar(caminho, numeros):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for numero in numeros:
            arquivo.write(f"USR-{numero:08X}\n")

def gerar(qtd_historico=2000000, qtd_consultas=500000, semente=7):
    random.seed(semente)
    qtd_desconhecidos = qtd_consultas // 2
    qtd_conhecidos = qtd_consultas - qtd_desconhecidos

    numeros = random.sample(range(16 ** 8), qtd_historico + qtd_desconhecidos)
    historico = numeros[:qtd_historico]
    desconhecidos = numeros[qtd_historico:]

    consultas = random.sample(historico, qtd_conhecidos) + desconhecidos
    random.shuffle(consultas)

    salvar("dados/historico.txt", historico)
    salvar("dados/consultas.txt", consultas)
    print(f"historico.txt: {len(historico)}, consultas.txt: {len(consultas)} "
          f"({qtd_conhecidos} conhecidos, {qtd_desconhecidos} desconhecidos)")

def main():
    config = ler_configuracao()
    gerar(config["gerar_historico"], config["gerar_consultas"], config["semente"])

if __name__ == "__main__":
    main()
