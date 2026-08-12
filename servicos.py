from datetime import datetime
from database import conectar

def cadastrar_transacao(descricao, valor, tipo, categoria, data=None):
    if data is None:
        data = datetime.now().strftime("%Y-%m-%d")

    with conectar() as conn:
        conn.execute(
            """
            INSERT INTO transacoes (descricao, valor, tipo, categoria, data)
            VALUES (?, ?, ?, ?, ?)
            """,
            (descricao, valor, tipo, categoria, data)
        )
        conn.commit()

def listar_transacoes():
    with conectar() as conn:
        return conn.execute(
            """
            SELECT id, descricao, valor, tipo, categoria, data
            FROM transacoes
            ORDER BY data DESC, id DESC
            """
        ).fetchall()

def excluir_transacao(id_transacao):
    with conectar() as conn:
        cursor = conn.execute(
            "DELETE FROM transacoes WHERE id = ?",
            (id_transacao,)
        )
        conn.commit()
        return cursor.rowcount > 0

def obter_resumo():
    with conectar() as conn:
        entradas = conn.execute(
            "SELECT COALESCE(SUM(valor), 0) FROM transacoes WHERE tipo = 'entrada'"
        ).fetchone()[0]

        saidas = conn.execute(
            "SELECT COALESCE(SUM(valor), 0) FROM transacoes WHERE tipo = 'saida'"
        ).fetchone()[0]

    return entradas, saidas, entradas - saidas
