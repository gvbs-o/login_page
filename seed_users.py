"""Inicializa o banco DuckDB com usuários padrão. Execute uma vez antes de rodar app.py."""

import hashlib
import duckdb
from datetime import datetime
from pathlib import Path

DB_DIR = Path(__file__).parent / "database"
DB_PATH = DB_DIR / "users.duckdb"


def _hash_password(senha: str) -> str:
    return hashlib.sha256(senha.encode()).hexdigest()


def run_seed() -> None:
    DB_DIR.mkdir(exist_ok=True)

    con = duckdb.connect(str(DB_PATH))
    con.sql("""
        CREATE TABLE IF NOT EXISTS db_users (
            nome_usuario   VARCHAR,
            email          VARCHAR,
            num_matricula  BIGINT PRIMARY KEY,
            area           VARCHAR,
            cargo          VARCHAR,
            tipo_perfil    VARCHAR,
            status_usuario VARCHAR,
            senha_hash     VARCHAR,
            dt_criacao     TIMESTAMP
        );
    """)

    users = [
        {
            "nome_usuario": "admin",
            "senha": "1",
            "cargo": "Administrador",
            "tipo_perfil": "Admin",
            "area": "TI",
            "num_matricula": 99999,
            "email": "admin@dominio.com",
        },
        {
            "nome_usuario": "user1",
            "senha": "password1",
            "cargo": "Analista",
            "tipo_perfil": "Analista",
            "area": "TI",
            "num_matricula": 10001,
            "email": "user1@dominio.com",
        },
        {
            "nome_usuario": "user2",
            "senha": "password2",
            "cargo": "Usuário",
            "tipo_perfil": "Usuário",
            "area": "Operações",
            "num_matricula": 10002,
            "email": "user2@empresa1.com",
        },
    ]

    now = datetime.now()
    for u in users:
        exists = con.execute(
            "SELECT 1 FROM db_users WHERE num_matricula = ?", [u["num_matricula"]]
        ).fetchone()

        if not exists:
            con.execute(
                """INSERT INTO db_users VALUES (?, ?, ?, ?, ?, ?, 'Ativo', ?, ?)""",
                [
                    u["nome_usuario"],
                    u["email"],
                    u["num_matricula"],
                    u["area"],
                    u["cargo"],
                    u["tipo_perfil"],
                    _hash_password(u["senha"]),
                    now,
                ],
            )
            print(f"[SEED] '{u['nome_usuario']}' inserido.")
        else:
            print(f"[SEED] '{u['nome_usuario']}' já existe — ignorado.")

    con.close()
    print("[SEED] Concluído.")
    print()
    print("Usuários disponíveis:")
    print("  Matrícula 99999 / senha: 1          (admin)")
    print("  Matrícula 10001 / senha: password1  (user1)")
    print("  Matrícula 10002 / senha: password2  (user2)")


if __name__ == "__main__":
    run_seed()
