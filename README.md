# Bookstore API - Django REST Framework

API REST desenvolvida com Django REST Framework configurada para deploy no Heroku com integração contínua.

## 📋 Pré-requisitos

- Python 3.9+
- Git
- Conta no [Heroku](https://signup.heroku.com/)
- Heroku CLI instalado ([Download](https://devcenter.heroku.com/articles/heroku-cli))
- Conta no GitHub

## 🚀 Configuração Local

1. **Clone o repositório**
```bash
git clone <seu-repositorio>
cd hiru
```

2. **Crie um ambiente virtual**
```bash
python -m venv env
# Windows
env\Scripts\activate
# Linux/Mac
source env/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Execute as migrações**
```bash
python manage.py migrate
```

5. **Crie um superusuário (opcional)**
```bash
python manage.py createsuperuser
```

6. **Execute o servidor local**
```bash
python manage.py runserver
```

Acesse: http://localhost:8000

## 🔧 Deploy no Heroku

### 1. Crie uma conta e instale o Heroku CLI

- Cadastre-se em: https://signup.heroku.com/
- Instale o Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

### 2. Login no Heroku

```bash
heroku login
```

### 3. Crie um novo app no Heroku

```bash
heroku create nome-do-seu-app
```

Ou crie pelo dashboard do Heroku: https://dashboard.heroku.com/apps

### 4. Configure as variáveis de ambiente no Heroku

```bash
# Secret Key (gere uma chave segura)
heroku config:set SECRET_KEY="sua-chave-secreta-aqui" -a nome-do-seu-app

# Debug (False para produção)
heroku config:set DEBUG=0 -a nome-do-seu-app

# Hosts permitidos (adicione seu domínio do Heroku)
heroku config:set DJANGO_ALLOWED_HOSTS="nome-do-seu-app.herokuapp.com" -a nome-do-seu-app
```

### 5. Configure o stack do Heroku para usar Docker

```bash
heroku stack:set container -a nome-do-seu-app
```

### 6. Conecte o Git com o Heroku

```bash
heroku git:remote -a nome-do-seu-app
```

### 7. Faça o deploy

```bash
git add .
git commit -m "Initial commit"
git push heroku main
```

Se sua branch principal for `master`:
```bash
git push heroku master
```

### 8. Execute as migrações no Heroku

```bash
heroku run python manage.py migrate -a nome-do-seu-app
```

### 9. Crie um superusuário no Heroku (opcional)

```bash
heroku run python manage.py createsuperuser -a nome-do-seu-app
```

### 10. Visualizar logs

```bash
heroku logs -t -a nome-do-seu-app
```

## 🔄 Integração Contínua com GitHub Actions

O projeto está configurado para deploy automático a cada commit na branch `main` ou `master`.
Workflow de deploy: `.github/workflows/deploy.yml`.

### Configurar Secrets no GitHub

1. Vá para o repositório no GitHub
2. Acesse: **Settings** → **Secrets and variables** → **Actions**
3. Adicione os seguintes secrets:

- `HEROKU_API_KEY`: Sua API Key do Heroku (encontre em: https://dashboard.heroku.com/account)
- `HEROKU_APP_NAME`: Nome do seu app no Heroku
- `HEROKU_EMAIL`: Seu email do Heroku

### Como funciona

- **Push para main/master**: Faz deploy automático no Heroku
- **Pull Request**: Executa testes automaticamente

## 📁 Estrutura do Projeto

```
hiru/
├── .github/
│   └── workflows/
│       ├── deploy.yml      # CI/CD para deploy
│       └── ci.yml          # Testes em PRs
├── bookstore/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py         # Configurações Django
│   ├── urls.py             # URLs principais
│   └── wsgi.py
├── .dockerignore
├── .gitignore
├── Dockerfile              # Configuração Docker
├── heroku.yml              # Configuração Heroku
├── manage.py
├── Procfile                # Comandos Heroku
├── pyproject.toml          # Dependências Poetry
├── README.md
├── requirements.txt        # Dependências pip
└── runtime.txt             # Versão Python
```

## 🔐 Variáveis de Ambiente

Configure as seguintes variáveis de ambiente:

- `SECRET_KEY`: Chave secreta do Django
- `DEBUG`: 0 para produção, 1 para desenvolvimento
- `DJANGO_ALLOWED_HOSTS`: Hosts permitidos (separados por espaço)
- `SQL_ENGINE`: Engine do banco de dados (padrão: sqlite3)
- `SQL_DATABASE`: Nome do banco de dados
- `SQL_USER`: Usuário do banco de dados
- `SQL_PASSWORD`: Senha do banco de dados
- `SQL_HOST`: Host do banco de dados
- `SQL_PORT`: Porta do banco de dados

## 🛠️ Comandos Úteis

```bash
# Coletar arquivos estáticos
python manage.py collectstatic

# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Abrir shell Django
python manage.py shell

# Verificar problemas no projeto
python manage.py check

# Rodar testes
python manage.py test
```

## 📚 Tecnologias Utilizadas

- Django 3.2+
- Django REST Framework
- Gunicorn (servidor WSGI)
- WhiteNoise (arquivos estáticos)
- PostgreSQL (produção)
- SQLite (desenvolvimento)
- Docker
- GitHub Actions
- Heroku

## 🔗 Links Úteis

- [Documentação Django](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Heroku Dev Center](https://devcenter.heroku.com/)
- [GitHub Actions](https://docs.github.com/actions)

## 📝 Notas Importantes

1. **Nunca commite a SECRET_KEY**: Use variáveis de ambiente
2. **DEBUG = False em produção**: Sempre desative o debug em produção
3. **Use PostgreSQL em produção**: Configure um banco de dados adequado
4. **Configure ALLOWED_HOSTS**: Adicione todos os domínios permitidos
5. **Mantenha requirements.txt atualizado**: Liste todas as dependências

## 🐛 Troubleshooting

### Erro de Secret Key
```bash
heroku config:set SECRET_KEY="nova-chave-secreta" -a nome-do-seu-app
```

### Erro de Static Files
```bash
heroku run python manage.py collectstatic --noinput -a nome-do-seu-app
```

### Resetar banco de dados Heroku
```bash
heroku pg:reset DATABASE -a nome-do-seu-app
heroku run python manage.py migrate -a nome-do-seu-app
```

## 📄 Licença

Este projeto está sob a licença MIT.
