# API Documentation

## Endpoints da API

Base URL: `http://localhost:8000/api/` (local) ou `https://seu-app.herokuapp.com/api/` (produção)

## Autenticação

A API suporta três métodos de autenticação:

1. **Token Authentication** (recomendado para produção)
2. **Session Authentication** (para uso no navegador)
3. **Basic Authentication** (apenas para testes)

### Obter Token de Autenticação

```http
POST /api/token/
Content-Type: application/json

{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

**Resposta:**
```json
{
  "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

**Usando o token nas requisições:**
```http
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

---

## Categories (Categorias)

### Listar todas as categorias

```http
GET /api/categories/
```

**Resposta:**
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Ficção",
      "slug": "ficcao",
      "description": "Livros de ficção",
      "active": true
    },
    {
      "id": 2,
      "title": "Técnico",
      "slug": "tecnico",
      "description": "Livros técnicos",
      "active": true
    }
  ]
}
```

### Criar categoria (requer autenticação)

```http
POST /api/categories/
Authorization: Token seu_token_aqui
Content-Type: application/json

{
  "title": "Romance",
  "slug": "romance",
  "description": "Livros de romance",
  "active": true
}
```

### Obter categoria específica

```http
GET /api/categories/{id}/
```

### Atualizar categoria (requer autenticação)

```http
PUT /api/categories/{id}/
PATCH /api/categories/{id}/
```

### Deletar categoria (requer autenticação)

```http
DELETE /api/categories/{id}/
```

---

## Products (Produtos)

### Listar todos os produtos

```http
GET /api/products/
```

**Parâmetros de consulta:**
- `category`: Filtrar por ID da categoria (ex: `?category=1`)
- `active`: Filtrar por status ativo (ex: `?active=true`)
- `search`: Buscar por título ou descrição (ex: `?search=django`)
- `ordering`: Ordenar resultados (ex: `?ordering=-price` ou `?ordering=title`)
- `page`: Número da página (ex: `?page=2`)

**Exemplos:**
```http
GET /api/products/?category=1&active=true
GET /api/products/?search=python&ordering=-price
GET /api/products/?page=2
```

**Resposta:**
```json
{
  "count": 10,
  "next": "http://localhost:8000/api/products/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "1984",
      "description": "Livro distópico de George Orwell",
      "price": "29.90",
      "active": true,
      "category": {
        "id": 1,
        "title": "Ficção",
        "slug": "ficcao",
        "description": "Livros de ficção",
        "active": true
      },
      "created_at": "2026-01-31T10:00:00Z",
      "updated_at": "2026-01-31T10:00:00Z"
    }
  ]
}
```

### Criar produto (requer autenticação)

```http
POST /api/products/
Authorization: Token seu_token_aqui
Content-Type: application/json

{
  "title": "Clean Code",
  "description": "Um guia para escrever código limpo",
  "price": "89.90",
  "active": true,
  "category_id": 2
}
```

### Obter produto específico

```http
GET /api/products/{id}/
```

### Atualizar produto (requer autenticação)

```http
PUT /api/products/{id}/
PATCH /api/products/{id}/
Authorization: Token seu_token_aqui
Content-Type: application/json

{
  "title": "Clean Code - Edição Atualizada",
  "price": "99.90"
}
```

### Deletar produto (requer autenticação)

```http
DELETE /api/products/{id}/
Authorization: Token seu_token_aqui
```

---

## Orders (Pedidos)

**Nota:** Todos os endpoints de pedidos requerem autenticação.

### Listar pedidos do usuário

```http
GET /api/orders/
Authorization: Token seu_token_aqui
```

**Resposta:**
```json
{
  "count": 1,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "user": "usuario",
      "items": [
        {
          "id": 1,
          "product": {
            "id": 1,
            "title": "1984",
            "description": "Livro distópico",
            "price": "29.90",
            "active": true,
            "category": {...}
          },
          "quantity": 2,
          "price": "29.90",
          "subtotal": "59.80"
        }
      ],
      "total": "59.80",
      "status": "pending",
      "created_at": "2026-01-31T10:00:00Z",
      "updated_at": "2026-01-31T10:00:00Z"
    }
  ]
}
```

### Criar pedido

```http
POST /api/orders/
Authorization: Token seu_token_aqui
Content-Type: application/json

{
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 3,
      "quantity": 1
    }
  ]
}
```

**Resposta:**
```json
{
  "id": 1,
  "user": "usuario",
  "items": [...],
  "total": "89.70",
  "status": "pending",
  "created_at": "2026-01-31T10:00:00Z",
  "updated_at": "2026-01-31T10:00:00Z"
}
```

### Obter pedido específico

```http
GET /api/orders/{id}/
Authorization: Token seu_token_aqui
```

### Cancelar pedido

```http
POST /api/orders/{id}/cancel/
Authorization: Token seu_token_aqui
```

**Resposta:**
```json
{
  "status": "Pedido cancelado com sucesso."
}
```

---

## Status Codes

- `200 OK` - Requisição bem-sucedida
- `201 Created` - Recurso criado com sucesso
- `204 No Content` - Recurso deletado com sucesso
- `400 Bad Request` - Dados inválidos
- `401 Unauthorized` - Autenticação necessária
- `403 Forbidden` - Sem permissão
- `404 Not Found` - Recurso não encontrado
- `500 Internal Server Error` - Erro no servidor

---

## Exemplos com cURL

### Obter token
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### Listar produtos
```bash
curl -X GET http://localhost:8000/api/products/
```

### Criar produto
```bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Authorization: Token seu_token_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Python Fluente",
    "description": "Programação clara, concisa e eficaz",
    "price": "119.90",
    "active": true,
    "category_id": 2
  }'
```

### Criar pedido
```bash
curl -X POST http://localhost:8000/api/orders/ \
  -H "Authorization: Token seu_token_aqui" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"product_id": 1, "quantity": 2},
      {"product_id": 2, "quantity": 1}
    ]
  }'
```

---

## Testando a API

### Django Admin

Acesse `/admin/` para gerenciar dados através da interface administrativa.

### Browsable API

O Django REST Framework fornece uma interface navegável. Acesse qualquer endpoint em seu navegador:
- http://localhost:8000/api/products/
- http://localhost:8000/api/categories/
- http://localhost:8000/api/orders/

### Ferramentas Recomendadas

- **Postman**: https://www.postman.com/
- **Insomnia**: https://insomnia.rest/
- **HTTPie**: https://httpie.io/
- **Thunder Client** (extensão VS Code)
