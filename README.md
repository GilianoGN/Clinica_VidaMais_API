# 🏥 Clínica Vida+ FastAPI

API REST desenvolvida com **FastAPI**, **SQLAlchemy**, **Pydantic** e autenticação **JWT** para gestão ambulatorial da **Clínica Vida+**, cobrindo usuários, autenticação, pacientes, médicos, agenda, atendimentos, exames e receitas.

## 📐 Diagrama de Classes (UML)
![Diagrama de Classes](/Class%20Diagram%20Vida%2B.jpg)

## 🛠️ Tecnologias e Ferramentas

- **Linguagem:** Python 3.10+
- **Framework Web:** FastAPI
- **Gerenciador de Dependências:** Poetry / `requirements.txt`
- **Servidor ASGI:** Uvicorn
- **Banco de Dados & Migrações:** PostgreSQL / SQLite, SQLAlchemy, Alembic
- **Validação de Dados:** Pydantic
- **Segurança & Autenticação:** JWT / OAuth2 Bearer Token
- **Testes:** Pytest
- **Deploy:** Render (`render-deploy.sh`)

## 📂 Estrutura do Projeto

A arquitetura segue uma divisão clara de responsabilidades no padrão MVC/Clean Architecture adaptado para APIs:

```text
Clinica_VidaMais_FastAPI/
├── migrations/           # Migrações de banco de dados (Alembic)
├── src/
│   ├── controllers/      # Rotas e endpoints HTTP
│   │   ├── co_agenda.py
│   │   ├── co_atendi.py
│   │   ├── co_auth.py
│   │   ├── co_exame.py
│   │   ├── co_medico.py
│   │   ├── co_paciente.py
│   │   ├── co_receita.py
│   │   └── co_user.py
│   ├── models/           # Modelos de dados / tabelas
│   ├── schemas/          # Schemas Pydantic (validação e DTOs)
│   ├── services/         # Regras de negócio e persistência
│   ├── views/            # Formatação de respostas
│   ├── config.py         # Configurações e variáveis de ambiente
│   ├── database.py       # Conexão com o banco de dados
│   ├── exceptions.py     # Tratamento customizado de exceções
│   ├── main.py           # Ponto de entrada da aplicação FastAPI
│   └── security.py       # Autenticação JWT e permissões
├── tests/                # Suíte de testes automatizados
├── .env.example          # Exemplo de variáveis de ambiente
├── alembic.ini           # Configuração do Alembic
├── create_admin.py       # Script para criação de usuário administrador
├── pyproject.toml        # Configuração do projeto / dependências (Poetry)
├── render-deploy.sh      # Script de deploy no Render
├── requirements.txt      # Dependências do projeto
└── README.md
```

## 🚀 Como Executar o Projeto
### Pró-requisitos
* Python 3.10 ou superior
* Poetry instalado ou pip (requirements.txt)
* Git instalado

### 1. Clonar e Instalar Dependências
```
Bash

git clone <URL_DO_REPOSITORIO_CLINICA_VIDAMAIS>
cd Clinica_VidaMais_FastAPI

# Com Poetry:
poetry install

# Ou com pip:
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

Copie o .env.example para .env e preencha as variáveis necessárias (como DATABASE_URL, SECRET_KEY, ALGORITHM e tempo de expiração do token) conforme definido em src/config.py.


### 3. Executar as Migrações
```
Bash

# Aplicar migrações (se aplicável):
alembic upgrade head

# Criar usuário administrador (se necessário):
python create_admin.py
```

### 4. Executar a aplicação
```
Bash

poetry run uvicorn src.main:app --reload
```


## 📑 Documentação Interativa (Swagger / Redoc)
Com o servidor rodando, acesse a documentação gerada automaticamente pelo FastAPI:
* __Swagger UI__: `http://127.0.0.1:8000/docs`


## Como acessar a API no ar
1. caminho:
    * Acesse a pagina: https://clinica-vidamais-api.onrender.com


## Autor
### Giliano G. Novais
Estudante de Análise e Desenvolvimento de Sistemas (Anhanguera Educacional) * Desenvolvedor em formação com foco em Back-End (Java / Spring Boot) e aplicações web FullStack.

* Portfólio: https://gilianogn.github.io/Portfolio/
* LinkedIn: https://linkedin.com/in/dev-giliano-gomes-novais/
* GitHub: https://githob.com/GilianoGN