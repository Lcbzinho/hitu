# Guia de Deploy no Heroku - Passo a Passo

Este guia fornece instruções detalhadas para fazer o deploy da aplicação Django REST Framework no Heroku.

## 📋 Checklist de Pré-requisitos

- [ ] Conta no Heroku criada
- [ ] Heroku CLI instalado
- [ ] Git instalado
- [ ] Repositório Git inicializado
- [ ] Conta no GitHub (para CI/CD)

## 🚀 Passos para Deploy

### Passo 1: Login no Heroku

```bash
heroku login
```

Isso abrirá uma janela do navegador para você fazer login.

### Passo 2: Criar App no Heroku

**Opção A - Via CLI:**
```bash
heroku create nome-do-seu-app
```

**Opção B - Via Dashboard:**
1. Acesse: https://dashboard.heroku.com/apps
2. Clique em "New" → "Create new app"
3. Escolha um nome único para sua aplicação
4. Selecione a região (United States ou Europe)
5. Clique em "Create app"

### Passo 3: Configurar Stack para Docker

```bash
heroku stack:set container -a nome-do-seu-app
```

### Passo 4: Configurar Variáveis de Ambiente

#### Gerar uma SECRET_KEY segura:

Execute no Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Ou use:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

#### Configure as variáveis:

```bash
# Secret Key (use a chave gerada acima)
heroku config:set SECRET_KEY="django-insecure-sua-chave-aqui" -a nome-do-seu-app

# Debug (0 = False para produção)
heroku config:set DEBUG=0 -a nome-do-seu-app

# Hosts permitidos (adicione o domínio do seu app)
heroku config:set DJANGO_ALLOWED_HOSTS="nome-do-seu-app.herokuapp.com localhost 127.0.0.1" -a nome-do-seu-app
```

#### Para usar PostgreSQL (recomendado para produção):

```bash
# Adicionar PostgreSQL add-on
heroku addons:create heroku-postgresql:mini -a nome-do-seu-app

# Configurar variáveis do banco (Heroku faz automaticamente com o add-on)
# Mas você pode verificar com:
heroku config -a nome-do-seu-app
```

### Passo 5: Conectar Git ao Heroku

```bash
# Conectar o repositório local ao Heroku
heroku git:remote -a nome-do-seu-app

# Verificar os remotes
git remote -v
```

Você deve ver algo como:
```
heroku  https://git.heroku.com/nome-do-seu-app.git (fetch)
heroku  https://git.heroku.com/nome-do-seu-app.git (push)
origin  https://github.com/seu-usuario/seu-repo.git (fetch)
origin  https://github.com/seu-usuario/seu-repo.git (push)
```

### Passo 6: Fazer o Deploy

```bash
# Adicionar todos os arquivos
git add .

# Fazer commit
git commit -m "Configuração inicial para Heroku"

# Push para o Heroku
git push heroku main
```

**Observação:** Se sua branch principal for `master`:
```bash
git push heroku master
```

### Passo 7: Executar Migrações

```bash
heroku run python manage.py migrate -a nome-do-seu-app
```

### Passo 8: Criar Superusuário (Opcional)

```bash
heroku run python manage.py createsuperuser -a nome-do-seu-app
```

### Passo 9: Abrir a Aplicação

```bash
heroku open -a nome-do-seu-app
```

Ou acesse: `https://nome-do-seu-app.herokuapp.com`

## 🔄 Configurar CI/CD com GitHub Actions

### Passo 1: Obter API Key do Heroku

1. Acesse: https://dashboard.heroku.com/account
2. Role até "API Key"
3. Clique em "Reveal" e copie a chave

### Passo 2: Configurar Secrets no GitHub

1. Vá para seu repositório no GitHub
2. Clique em **Settings**
3. No menu lateral, clique em **Secrets and variables** → **Actions**
4. Clique em **New repository secret**
5. Adicione os seguintes secrets:

**HEROKU_API_KEY**
- Name: `HEROKU_API_KEY`
- Secret: Cole sua API Key do Heroku

**HEROKU_APP_NAME**
- Name: `HEROKU_APP_NAME`
- Secret: `nome-do-seu-app`

**HEROKU_EMAIL**
- Name: `HEROKU_EMAIL`
- Secret: `seu-email@example.com`

### Passo 3: Push para o GitHub

```bash
# Adicionar remote do GitHub (se ainda não adicionou)
git remote add origin https://github.com/seu-usuario/seu-repo.git

# Push para o GitHub
git push -u origin main
```

### Passo 4: Verificar Deploy Automático

1. Acesse seu repositório no GitHub
2. Clique na aba **Actions**
3. Você verá o workflow "Deploy to Heroku" em execução
4. Aguarde a conclusão do deploy

Agora, cada vez que você fizer push para a branch `main` ou `master`, o deploy será feito automaticamente!

## 📊 Verificar Status e Logs

### Ver logs em tempo real:
```bash
heroku logs -t -a nome-do-seu-app
```

### Ver status da aplicação:
```bash
heroku ps -a nome-do-seu-app
```

### Ver configurações:
```bash
heroku config -a nome-do-seu-app
```

### Restart da aplicação:
```bash
heroku restart -a nome-do-seu-app
```

## 🐛 Solução de Problemas Comuns

### Erro: "No app specified"
```bash
# Adicione -a nome-do-seu-app em todos os comandos
heroku logs -a nome-do-seu-app
```

### Erro: "Push rejected"
```bash
# Certifique-se de que o stack está configurado para container
heroku stack:set container -a nome-do-seu-app
```

### Erro 500 na aplicação
```bash
# Verifique os logs
heroku logs -t -a nome-do-seu-app

# Verifique as variáveis de ambiente
heroku config -a nome-do-seu-app

# Certifique-se de que SECRET_KEY está configurada
heroku config:set SECRET_KEY="sua-chave" -a nome-do-seu-app
```

### Static files não carregam
```bash
# Execute collectstatic
heroku run python manage.py collectstatic --noinput -a nome-do-seu-app
```

### Resetar banco de dados
```bash
# CUIDADO: Isso apaga todos os dados!
heroku pg:reset DATABASE -a nome-do-seu-app
heroku run python manage.py migrate -a nome-do-seu-app
heroku run python manage.py createsuperuser -a nome-do-seu-app
```

## 📱 Comandos Úteis do Heroku

```bash
# Abrir dashboard do Heroku
heroku dashboard -a nome-do-seu-app

# Abrir aplicação no navegador
heroku open -a nome-do-seu-app

# Executar comandos no Heroku
heroku run python manage.py shell -a nome-do-seu-app

# Escalar dynos (alterar recursos)
heroku ps:scale web=1 -a nome-do-seu-app

# Ver add-ons instalados
heroku addons -a nome-do-seu-app

# Ver releases (histórico de deploys)
heroku releases -a nome-do-seu-app

# Rollback para versão anterior
heroku rollback -a nome-do-seu-app
```

## 🔐 Boas Práticas de Segurança

1. **Nunca commite secrets**: Use variáveis de ambiente
2. **DEBUG = False em produção**: Sempre desative o debug
3. **Use HTTPS**: Heroku fornece SSL gratuito
4. **Configure ALLOWED_HOSTS**: Restrinja os hosts permitidos
5. **Use PostgreSQL**: Não use SQLite em produção
6. **Mantenha dependências atualizadas**: Atualize regularmente

## 📚 Recursos Adicionais

- [Heroku Dev Center](https://devcenter.heroku.com/)
- [Heroku Python Support](https://devcenter.heroku.com/articles/python-support)
- [Django on Heroku](https://devcenter.heroku.com/categories/working-with-django)
- [Heroku Container Registry](https://devcenter.heroku.com/articles/container-registry-and-runtime)

## ✅ Checklist Final

- [ ] App criado no Heroku
- [ ] Stack configurado para container
- [ ] Variáveis de ambiente configuradas
- [ ] Git conectado ao Heroku
- [ ] Deploy realizado com sucesso
- [ ] Migrações executadas
- [ ] Superusuário criado
- [ ] Aplicação acessível
- [ ] Secrets configurados no GitHub
- [ ] CI/CD funcionando

## 🎉 Parabéns!

Se você seguiu todos os passos, sua aplicação Django REST Framework está rodando no Heroku com deploy automático a cada commit!
