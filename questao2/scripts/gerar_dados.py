import random

CENARIOS = [("A", 100, 500), ("B", 5000, 25000), ("C", 50000, 250000)]

def sortear_conexoes(primeiro, ultimo, quantidade):
    conexoes = []
    for municipio in range(primeiro + 1, ultimo + 1):
        conexoes.append((municipio, random.randint(primeiro, municipio - 1), random.randint(1, 1000)))
    while len(conexoes) < quantidade:
        conexoes.append((random.randint(primeiro, ultimo), random.randint(primeiro, ultimo), random.randint(1, 1000)))
    return conexoes

def salvar(caminho, n, conexoes):
    random.shuffle(conexoes)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(f"{n} {len(conexoes)}\n")
        for a, b, custo in conexoes:
            arquivo.write(f"{a} {b} {custo}\n")
    print(f"{caminho}: {n} municípios, {len(conexoes)} conexões")

def main(semente=42):
    random.seed(semente)
    for nome, n, m in CENARIOS:
        salvar(f"dados/rede_{nome}.txt", n, sortear_conexoes(1, n, m))

    desconectada = sortear_conexoes(1, 6, 10) + sortear_conexoes(7, 10, 5)
    salvar("dados/rede_desconectada.txt", 12, desconectada)

if __name__ == "__main__":
    main()
