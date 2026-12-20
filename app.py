import sqlite3

def criar_banco():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', '123456')")
    conn.commit()
    return conn

def fazer_login(conn, usuario, senha):
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha),
    )
    return cur.fetchone()

if __name__ == "__main__":
    conn = criar_banco()
    user = input("Usuário: ")
    pwd = input("Senha: ")
    if fazer_login(conn, user, pwd):
        print("Acesso liberado.")
    else:
        print("Usuário ou senha inválidos.")
