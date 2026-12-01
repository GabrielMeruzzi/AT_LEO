import json
import sys
import time

from bloom import adicionar, criar_filtro, talvez_contem
from repositorio import criar_repositorio, existe_no_repositorio

# Lê os parâmetros do arquivo config.json:
#   historico       - arquivo com os identificadores do histórico (lista negra), um por linha
#   consultas       - arquivo com os identificadores a consultar, um por linha
#   saida           - arquivo onde é gravada a classificação de cada consulta
#   n               - quantidade de identificadores no histórico (conte as linhas do arquivo)
#   taxa            - taxa máxima de alarmes falsos em porcentagem, maior que 0 e menor que 100 (ex.: 1 = 1%)
#   gerar_historico - só para o gerar_dados.py: quantidade de identificadores do histórico a gerar
#   gerar_consultas - só para o gerar_dados.py: quantidade de consultas a gerar
#   semente         - só para o gerar_dados.py: semente do sorteio (mesma semente, mesmos dados)
def ler_configuracao():
    with open("config.json", encoding="utf-8") as arquivo:
        config = json.load(arquivo)
    if config["n"] <= 0 or not 0 < config["taxa"] < 100:
        sys.exit("config.json: use n maior que 0 e taxa entre 0 e 100 (ex.: 1 = 1%)")
    return config

def construir_filtro(caminho_historico, n, taxa):
    filtro = criar_filtro(n, taxa)
    carregados = 0
    memoria_ids = 0
    with open(caminho_historico, encoding="utf-8-sig") as arquivo:
        for linha in arquivo:
            identificador = linha.strip()
            if identificador:
                adicionar(filtro, identificador)
                carregados += 1
                memoria_ids += sys.getsizeof(identificador)
    return filtro, carregados, memoria_ids

def classificar(identificador, filtro, conexao):
    if not talvez_contem(filtro, identificador):
        return "DEFINITIVAMENTE_DESCONHECIDO", "DISPENSADA"
    if existe_no_repositorio(conexao, identificador):
        return "POSSIVELMENTE_CONHECIDO", "ENCONTRADO"
    return "POSSIVELMENTE_CONHECIDO", "NÃO_ENCONTRADO"

def formatar(identificador, classificacao, verificacao):
    return f"{identificador}\nClassificação: {classificacao}\nVerificação definitiva: {verificacao}\n"

def processar_consultas(caminho_consultas, caminho_saida, filtro, conexao):
    consultas = 0
    dispensadas = 0
    encontrados = 0
    alarmes_falsos = 0
    with open(caminho_consultas, encoding="utf-8-sig") as entrada, open(caminho_saida, "w", encoding="utf-8") as saida:
        for linha in entrada:
            identificador = linha.strip()
            if identificador:
                classificacao, verificacao = classificar(identificador, filtro, conexao)
                saida.write(formatar(identificador, classificacao, verificacao))
                consultas += 1
                if verificacao == "DISPENSADA":
                    dispensadas += 1
                elif verificacao == "ENCONTRADO":
                    encontrados += 1
                else:
                    alarmes_falsos += 1
    return {
        "consultas": consultas, "dispensadas": dispensadas, "verificacoes": encontrados + alarmes_falsos,
        "encontrados": encontrados, "alarmes_falsos": alarmes_falsos,
    }

def executar(historico, consultas, n, taxa, saida):
    inicio = time.perf_counter()
    filtro, carregados, memoria_ids = construir_filtro(historico, n, taxa)
    tempo_filtro = time.perf_counter() - inicio

    inicio = time.perf_counter()
    conexao = criar_repositorio(historico)
    tempo_banco = time.perf_counter() - inicio

    inicio = time.perf_counter()
    contadores = processar_consultas(consultas, saida, filtro, conexao)
    tempo_consultas = time.perf_counter() - inicio
    conexao.close()

    desconhecidos = contadores["dispensadas"] + contadores["alarmes_falsos"]
    taxa_observada = 0.0
    if desconhecidos > 0:
        taxa_observada = contadores["alarmes_falsos"] / desconhecidos

    metricas = {
        "n": n, "taxa": taxa, "m": filtro["m"], "k": filtro["k"], "carregados": carregados,
        "memoria_filtro": sys.getsizeof(filtro["bits"]), "memoria_ids": memoria_ids,
        "tempo_filtro": tempo_filtro, "tempo_banco": tempo_banco, "tempo_consultas": tempo_consultas,
        "taxa_observada": taxa_observada,
    }
    metricas.update(contadores)
    return metricas

def gerar_relatorio(m):
    megabyte = 1024 * 1024
    reducao = 1 - m["memoria_filtro"] / m["memoria_ids"]
    return (
        "Relatório de execução\n"
        f"Registros esperados (n): {m['n']}\n"
        f"Registros carregados: {m['carregados']}\n"
        f"Taxa desejada de alarmes falsos: {m['taxa']}%\n"
        f"Tamanho do filtro (m): {m['m']} posições\n"
        f"Posições por identificador (k): {m['k']}\n"
        "\nMemória\n"
        f"Filtro de Bloom: {m['memoria_filtro'] / megabyte:.2f} MB\n"
        f"Identificadores completos (strings): {m['memoria_ids'] / megabyte:.2f} MB\n"
        f"Redução de memória: {reducao:.1%}\n"
        "\nTempo\n"
        f"Construção do filtro: {m['tempo_filtro']:.2f} s\n"
        f"Carga do repositório SQLite: {m['tempo_banco']:.2f} s\n"
        f"Execução das consultas: {m['tempo_consultas']:.2f} s\n"
        "\nClassificações\n"
        f"Consultas processadas: {m['consultas']}\n"
        f"Dispensadas (DEFINITIVAMENTE_DESCONHECIDO): {m['dispensadas']}\n"
        f"Verificações definitivas: {m['verificacoes']}\n"
        f"  Encontrados: {m['encontrados']}\n"
        f"  Alarmes falsos: {m['alarmes_falsos']}\n"
        f"Taxa observada de alarmes falsos: {m['taxa_observada']:.4%}\n"
    )

def consultar_um(identificador, config):
    filtro, _, _ = construir_filtro(config["historico"], config["n"], config["taxa"])
    conexao = criar_repositorio(config["historico"])
    classificacao, verificacao = classificar(identificador, filtro, conexao)
    conexao.close()
    print(formatar(identificador, classificacao, verificacao))

def main():
    config = ler_configuracao()
    if len(sys.argv) > 1:
        consultar_um(sys.argv[1], config)
        return

    metricas = executar(config["historico"], config["consultas"], config["n"], config["taxa"], config["saida"])
    relatorio = gerar_relatorio(metricas)
    print(relatorio)
    with open("resultados/relatorio.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(relatorio)
    print(f"Classificações gravadas em: {config['saida']}")

if __name__ == "__main__":
    main()
