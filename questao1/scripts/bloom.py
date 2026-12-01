import hashlib
import math

def criar_filtro(n=2000000, taxa=1):
    m = math.ceil(-n * math.log(taxa / 100) / (math.log(2) ** 2))
    k = max(1, round(m / n * math.log(2)))
    return {"m": m, "k": k, "bits": bytearray(m)}

def posicoes(filtro, identificador):
    resumo = hashlib.md5(identificador.encode()).digest()
    h1 = int.from_bytes(resumo[:8], "big")
    h2 = int.from_bytes(resumo[8:], "big")
    lista = []
    for i in range(filtro["k"]):
        lista.append((h1 + i * h2) % filtro["m"])
    return lista

def adicionar(filtro, identificador):
    for posicao in posicoes(filtro, identificador):
        filtro["bits"][posicao] = 1

def talvez_contem(filtro, identificador):
    for posicao in posicoes(filtro, identificador):
        if filtro["bits"][posicao] == 0:
            return False
    return True
