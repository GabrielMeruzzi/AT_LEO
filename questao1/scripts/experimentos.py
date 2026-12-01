from sentinela import executar, gerar_relatorio, ler_configuracao

CONFIGURACOES = [("A", 5), ("B", 1), ("C", 0.1)]

def main():
    config = ler_configuracao()
    texto = ""
    for nome, taxa in CONFIGURACOES:
        print(f"Executando configuração {nome}...")
        metricas = executar(config["historico"], config["consultas"], config["n"], taxa, f"resultados/resultado_{nome}.txt")
        texto += f"Configuração {nome}\n{gerar_relatorio(metricas)}\n"

    print(texto)
    with open("resultados/experimentos.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(texto)

if __name__ == "__main__":
    main()
