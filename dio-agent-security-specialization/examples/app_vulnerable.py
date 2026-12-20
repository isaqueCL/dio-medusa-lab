"""Demonstração LOCAL e intencionalmente vulnerável de SQL Injection.

Use apenas para estudo em memória. Não conecte este exemplo a bancos reais.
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


def login_vulneravel(conexao, usuario, senha):
    # FALHA: entrada do usuário é concatenada diretamente na sintaxe SQL.
    consulta = (
        "SELECT id, usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha_teste = '{senha}'"
    )
    return conexao.execute(consulta).fetchall()


def main():
    conexao = criar_banco()
    print("Login legítimo:")
    print(login_vulneravel(conexao, "ana", "senha-ficticia-ana"))

    # Payload didático: altera a lógica apenas no banco em memória.
    entrada_de_teste = "' OR '1'='1' -- "
    print("\nEntrada de teste SQLi:")
    print(login_vulneravel(conexao, entrada_de_teste, "qualquer-coisa"))
    conexao.close()


if __name__ == "__main__":
    main()
