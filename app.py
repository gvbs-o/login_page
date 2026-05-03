"""Tela de login — Streamlit + DuckDB, sem dependências externas."""

import re
import streamlit as st
from auth import authenticate, ensure_session_state, get_user_info

st.set_page_config(page_title="Login", layout="centered")

ensure_session_state()

# ── Sessão ativa ──────────────────────────────────────────────────────────────
if st.session_state.logged_in:
    st.success(f"Bem-vindo, **{st.session_state.user_nome}**!")
    st.write(f"**Área:** {st.session_state.user_area}")
    st.write(f"**E-mail:** {st.session_state.user_email}")
    st.write(f"**Matrícula:** {st.session_state.user_matricula}")
    if st.button("Sair"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.user_nome = ""
        st.session_state.user_email = ""
        st.session_state.user_area = ""
        st.session_state.user_matricula = ""
        st.rerun()
    st.stop()

# ── Formulário de login ───────────────────────────────────────────────────────
st.title("Login")

login_type_label = st.radio(
    "Entrar com",
    options=["Matrícula", "E-mail"],
    horizontal=True,
)
login_mode = "matricula" if login_type_label == "Matrícula" else "email"

if login_mode == "matricula":
    identifier_raw = st.text_input("Matrícula", max_chars=5)
    identifier = "".join(filter(str.isdigit, identifier_raw))
else:
    identifier = st.text_input("E-mail")

password = st.text_input("Senha", type="password")

if st.button("Entrar"):
    input_error: str | None = None

    if login_mode == "matricula":
        if len(identifier) != 5:
            input_error = "Matrícula deve conter exatamente 5 dígitos."
    else:
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", identifier.strip()):
            input_error = "Formato de e-mail inválido."

    if input_error:
        st.error(input_error)
    elif not password:
        st.error("Informe a senha.")
    elif authenticate(identifier, password, login_mode):
        st.session_state.logged_in = True
        st.session_state.username = identifier
        user_info = get_user_info(identifier, login_mode)
        if user_info:
            st.session_state.user_nome = user_info["nome_usuario"]
            st.session_state.user_email = user_info["email"]
            st.session_state.user_area = user_info["area"]
            st.session_state.user_matricula = user_info["num_matricula"]
        st.rerun()
    else:
        st.error("Identificador ou senha incorretos.")
