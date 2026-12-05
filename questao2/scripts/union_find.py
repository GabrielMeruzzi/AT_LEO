def criar_grupos(n):
    return {"pai": list(range(n + 1)), "tamanho": [1] * (n + 1), "quantidade": n}

def encontrar(grupos, municipio):
    pai = grupos["pai"]
    if pai[municipio] != municipio:
        pai[municipio] = encontrar(grupos, pai[municipio])
    return pai[municipio]

def unir(grupos, a, b):
    raiz_a = encontrar(grupos, a)
    raiz_b = encontrar(grupos, b)
    if raiz_a == raiz_b:
        return False
    if grupos["tamanho"][raiz_a] < grupos["tamanho"][raiz_b]:
        raiz_a, raiz_b = raiz_b, raiz_a
    grupos["pai"][raiz_b] = raiz_a
    grupos["tamanho"][raiz_a] += grupos["tamanho"][raiz_b]
    grupos["quantidade"] -= 1
    return True
