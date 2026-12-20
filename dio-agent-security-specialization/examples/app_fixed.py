"""Versão corrigida: usa parâmetros vinculados no SQLite.
O banco é efêmero e contém somente registros fictícios.
"""

import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha_teste TEXT)"
    )
    conexao.executemany(
        "INSERT INTO usuarios (usuario, senha_teste) VALUES (?, ?)",
        [
            ("ana", "senha-ficticia-ana"),
            ("bruno", "senha-ficticia-bruno"),
        ],
    )
    return conexao


def login_seguro(conexao, usuario, senha):
    # CORREÇÃO: estrutura SQL e valores são enviados separadamente.
    consulta = (
        "SELECT id, usuario FROM usuarios "
        "WHERE usuario = ? AND senha_teste = ?"
    )
    return conexao.execute(consulta, (usuario, senha)).fetchall()


def main():
    conexao = criar_banco()
    print("Login legítimo:")
    print(login_seguro(conexao, "ana", "senha-ficticia-ana"))

    entrada_de_teste = "' OR '1'='1' -- "
    print("\nA mesma entrada, agora tratada como dado literal:")
    print(login_seguro(conexao, entrada_de_teste, "qualquer-coisa"))
    conexao.close()


if __name__ == "__main__":
    main()
