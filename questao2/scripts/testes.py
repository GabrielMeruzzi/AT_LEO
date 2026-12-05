from kruskal import kruskal

def testar_rede_pequena():
    selecionadas, grupos = kruskal(4, [(3, 1, 3), (1, 1, 2), (4, 3, 4), (2, 2, 3)])
    assert selecionadas == [(1, 2, 1, 3), (2, 3, 2, 2), (3, 4, 4, 1)]

def testar_rede_desconectada():
    selecionadas, grupos = kruskal(4, [(3, 1, 2), (4, 3, 4)])
    assert grupos["quantidade"] == 2

def testar_mesmo_custo():
    selecionadas, grupos = kruskal(3, [(5, 1, 2), (5, 2, 3), (5, 1, 3)])
    assert len(selecionadas) == 2

def main():
    testar_rede_pequena()
    testar_rede_desconectada()
    testar_mesmo_custo()
    print("Todos os testes passaram")

if __name__ == "__main__":
    main()
