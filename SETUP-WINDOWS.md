# Guia de Instalação e Setup - Windows

## ⚠️ Python não detectado no sistema!

Antes de continuar, você precisa instalar o Python.

## 📥 Passo 1: Instalar Python

### Opção A - Instalador Oficial (Recomendado)

1. **Baixe o Python 3.9 ou superior:**
   - Acesse: https://www.python.org/downloads/
   - Clique em "Download Python 3.x.x"

2. **Execute o instalador:**
   - ✅ **IMPORTANTE**: Marque "Add Python to PATH"
   - Clique em "Install Now"
   - Aguarde a instalação

3. **Verifique a instalação:**
   ```powershell
   python --version
   ```

### Opção B - Microsoft Store

1. Abra a Microsoft Store
2. Pesquise por "Python 3.11" ou "Python 3.10"
3. Clique em "Obter" ou "Instalar"
4. Aguarde a instalação

## 🚀 Passo 2: Configurar o Projeto

Após instalar o Python, execute os comandos abaixo **um por um** no PowerShell:

### 1. Criar ambiente virtual

```powershell
cd C:\Users\gabri\Downloads\hiru
python -m venv env
```

### 2. Ativar ambiente virtual

```powershell
.\env\Scripts\Activate
```

Você verá `(env)` no início da linha do terminal.

### 3. Atualizar pip

```powershell
python -m pip install --upgrade pip
```

### 4. Instalar dependências

```powershell
pip install -r requirements.txt
```

### 5. Criar migrações

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 6. Criar superusuário

```powershell
python manage.py createsuperuser
```

Preencha:
- Username: `admin` (ou o que preferir)
- Email: seu email (pode deixar em branco)
- Password: senha segura
- Password (again): repita a senha

### 7. Executar servidor

```powershell
python manage.py runserver
```

### 8. Testar a aplicação

Abra o navegador e acesse:

- **Admin**: http://localhost:8000/admin/
- **API Products**: http://localhost:8000/api/products/
- **API Categories**: http://localhost:8000/api/categories/
- **API Orders**: http://localhost:8000/api/orders/

## 📝 Comandos de Referência Rápida

```powershell
# Ativar ambiente virtual
.\env\Scripts\Activate

# Instalar dependências
pip install -r requirements.txt

# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Executar servidor
python manage.py runserver

# Rodar testes
python manage.py test

# Desativar ambiente virtual
deactivate
```

## 🔧 Troubleshooting

### Erro: "pip não é reconhecido"
```powershell
python -m pip install pacote
```

### Erro: "Execution Policy"
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Erro ao ativar ambiente virtual
```powershell
# Tente com PowerShell como Administrador
Set-ExecutionPolicy RemoteSigned

# Ou use o método alternativo:
.\env\Scripts\activate.bat
```

### Erro de permissão no Windows
```powershell
# Execute o PowerShell como Administrador
# Clique com botão direito no PowerShell > "Executar como administrador"
```

## 📊 Testando a API

### Com o navegador
1. Acesse http://localhost:8000/api/products/
2. Use a interface do Django REST Framework

### Com PowerShell (Invoke-RestMethod)

```powershell
# Listar produtos
Invoke-RestMethod -Uri "http://localhost:8000/api/products/" -Method GET

# Obter token de autenticação
$body = @{
    username = "admin"
    password = "sua_senha"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://localhost:8000/api/token/" -Method POST -Body $body -ContentType "application/json"
$token = $response.token

# Criar produto (com autenticação)
$headers = @{
    "Authorization" = "Token $token"
}

$produto = @{
    title = "Python Fluente"
    description = "Livro sobre Python"
    price = "89.90"
    active = $true
    category_id = 1
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/products/" -Method POST -Headers $headers -Body $produto -ContentType "application/json"
```

## 🎯 Próximos Passos Após Testar Localmente

1. **Inicializar Git**
```powershell
git init
git add .
git commit -m "Initial commit: Bookstore API"
```

2. **Criar repositório no GitHub**
- Acesse https://github.com/new
- Crie um novo repositório
- Copie a URL

3. **Conectar e fazer push**
```powershell
git remote add origin https://github.com/seu-usuario/seu-repo.git
git branch -M main
git push -u origin main
```

4. **Configurar Heroku**
- Siga o guia em `DEPLOY.md`

## ✅ Checklist

- [ ] Python instalado (3.9+)
- [ ] Ambiente virtual criado e ativado
- [ ] Dependências instaladas
- [ ] Migrações executadas
- [ ] Superusuário criado
- [ ] Servidor rodando
- [ ] Admin acessível
- [ ] API respondendo
- [ ] Testes passando
- [ ] Git inicializado
- [ ] Repositório no GitHub criado
- [ ] Deploy no Heroku configurado

## 🆘 Precisa de Ajuda?

Se encontrar problemas, verifique:
1. Python está no PATH?
2. Ambiente virtual está ativado?
3. Todas as dependências foram instaladas?
4. As migrações foram executadas?

## 📚 Documentação

- `README.md` - Visão geral
- `DEPLOY.md` - Guia de deploy no Heroku
- `API.md` - Documentação da API
- `CHECKLIST.md` - Checklist completo

Boa sorte! 🚀
