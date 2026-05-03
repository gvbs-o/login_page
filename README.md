# login_page

Tela de login em Streamlit com autenticação via DuckDB local.  

## Estrutura

```
login_page/
├── app.py           # Tela de login (Streamlit)
├── auth.py          # Autenticação + controle de sessão (DuckDB)
├── seed_users.py    # Inicializa o banco com usuários padrão
├── requirements.txt # Dependências mínimas
└── database/        # Criado automaticamente pelo seed_users.py
    └── users.duckdb
```

## Passo a passo

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Inicializar o banco de dados

```bash
python seed_users.py
```

Cria o arquivo `database/users.duckdb` e insere os usuários padrão.  
Execute apenas uma vez (ou sempre que quiser resetar os dados).

### 3. Subir a aplicação

```bash
streamlit run app.py
```

Acesse `http://localhost:8501` no navegador.

---

## Credenciais de teste

| Tipo       | Identificador        | Senha       | Perfil |
|------------|----------------------|-------------|--------|
| Matrícula  | `99999`              | `1`         | Admin  |
| Matrícula  | `10001`              | `password1` | Analista |
| Matrícula  | `10002`              | `password2` | Usuário |
| E-mail     | `admin@dominio.com`  | `1`         | Admin  |
| E-mail     | `user1@dominio.com`  | `password1` | Analista |
| E-mail     | `user2@empresa1.com` | `password2` | Usuário |
