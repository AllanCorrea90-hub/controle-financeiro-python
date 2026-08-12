import sqlite3

DB_NAME = "financeiro.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def inicializar_banco():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                tipo TEXT NOT NULL CHECK(tipo IN ('entrada', 'saida')),
                categoria TEXT NOT NULL,
                data TEXT NOT NULL
            )
        """)
        conn.commit()
