import sqlite3

def criar_repositorio(caminho_historico, caminho_banco="dados/historico.db"):
    conexao = sqlite3.connect(caminho_banco)
    conexao.execute("DROP TABLE IF EXISTS historico")
    conexao.execute("CREATE TABLE historico (id TEXT)")
    with open(caminho_historico, encoding="utf-8-sig") as arquivo:
        for linha in arquivo:
            identificador = linha.strip()
            if identificador:
                conexao.execute("INSERT INTO historico VALUES (?)", (identificador,))
    conexao.execute("CREATE INDEX idx_id ON historico (id)")
    conexao.commit()
    return conexao

def existe_no_repositorio(conexao, identificador):
    cursor = conexao.execute("SELECT 1 FROM historico WHERE id = ?", (identificador,))
    return cursor.fetchone() is not None
