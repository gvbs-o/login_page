"""Autenticação e sessão — DuckDB local, sem dependências externas."""

import hashlib
import duckdb
import streamlit as st
from pathlib import Path

DB_PATH = Path(__file__).parent / "database" / "users.duckdb"


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def authenticate(identifier: str, password: str, login_type: str = "matricula") -> bool:
    """
    Valida credenciais consultando o DuckDB diretamente.

    Args:
        identifier: matrícula (5 dígitos) ou e-mail.
        password:   senha em texto claro.
        login_type: 'matricula' | 'email'

    Returns:
        True se autenticado, False caso contrário.
    """
    if not DB_PATH.exists():
        st.error("Banco de dados não encontrado. Execute `python seed_users.py` primeiro.")
        return False
    try:
        if login_type == "matricula":
            col = "num_matricula"
            lookup_val: int | str = int(identifier)
        else:
            col = "email"
            lookup_val = identifier.strip().lower()

        with duckdb.connect(str(DB_PATH), read_only=True) as con:
            row = con.execute(
                f"SELECT senha_hash FROM db_users WHERE {col} = ?",
                [lookup_val],
            ).fetchone()

        if row is None:
            return False
        return row[0] == _hash_password(password)

    except Exception:
        return False


def get_user_info(identifier: str, login_type: str = "matricula") -> dict | None:
    """Retorna dados do usuário para popular a sessão após login."""
    if not DB_PATH.exists():
        return None
    try:
        if login_type == "matricula":
            col = "num_matricula"
            lookup_val: int | str = int(identifier)
        else:
            col = "email"
            lookup_val = identifier.strip().lower()

        with duckdb.connect(str(DB_PATH), read_only=True) as con:
            row = con.execute(
                f"SELECT nome_usuario, email, area, num_matricula "
                f"FROM db_users WHERE {col} = ?",
                [lookup_val],
            ).fetchone()

        if row is None:
            return None

        return {
            "nome_usuario":  row[0],
            "email":         row[1],
            "area":          row[2],
            "num_matricula": str(row[3]),
        }

    except Exception:
        return None


def ensure_session_state() -> None:
    """Garante que as chaves de sessão existam antes de qualquer acesso."""
    st.session_state.setdefault("logged_in", False)
    st.session_state.setdefault("username", "")
    st.session_state.setdefault("user_nome", "")
    st.session_state.setdefault("user_email", "")
    st.session_state.setdefault("user_area", "")
    st.session_state.setdefault("user_matricula", "")
