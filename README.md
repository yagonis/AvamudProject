# 🏪 AVAMUD - Sistema de Gerenciamento

**Associação de Vendedores Ambulantes de Diamantina**

Sistema completo de gerenciamento de membros, pagamentos e relatórios para associações de vendedores ambulantes. Desenvolvido com FastAPI (Backend) e React (Frontend).

[![FastAPI](https://img.shields.io/badge/FastAPI-0.122.0-009688?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19.2.0-61DAFB?style=flat&logo=react)](https://react.dev/)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat&logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Tecnologias](#️-tecnologias)
- [Arquitetura](#-arquitetura)
- [Instalação](#-instalação)
- [Configuração](#️-configuração)
- [Uso](#-uso)
- [API Endpoints](#-api-endpoints)
- [Credenciais de Teste](#-credenciais-de-teste)
- [Deploy](#-deploy)
- [Contribuindo](#-contribuindo)
- [Licença](#-licença)

---

## 📖 Sobre o Projeto

O **AVAMUD** é um sistema web completo desenvolvido para gerenciar associações de vendedores ambulantes. O sistema permite:

- **Gestão de Membros**: Cadastro completo com endereços e informações de contato
- **Controle Financeiro**: Pagamentos mensais, comprovantes e histórico de transações
- **Validação de Pagamentos**: Fluxo de aprovação com upload de comprovantes
- **Relatórios**: Inadimplência, arrecadação mensal e status financeiro
- **Documentos**: Geração automática de recibos e declarações em PDF
- **Autenticação**: Sistema seguro com JWT e controle de permissões (ADMIN, TREASURER, MEMBER)

---

## ✨ Funcionalidades

### 🔐 Autenticação & Autorização
- [x] Login com JWT (JSON Web Tokens)
- [x] Recuperação de senha via código
- [x] 3 níveis de acesso: Administrador, Tesoureiro e Membro
- [x] Proteção de rotas por permissão

### 👥 Gestão de Usuários
- [x] CRUD completo de membros
- [x] Soft delete (inativação) e reativação
- [x] Múltiplos endereços por usuário
- [x] Status financeiro automático (Regular/Irregular)
- [x] Histórico de entrada na associação

### 💰 Gestão de Pagamentos
- [x] Criação individual ou em lote de mensalidades
- [x] Upload de comprovante de pagamento
- [x] Fluxo de validação (Pendente → Em Análise → Aprovado/Rejeitado)
- [x] Configuração do valor padrão da mensalidade
- [x] Histórico completo de alterações (Audit Trail)
- [x] Observações em cada pagamento

### 📊 Relatórios & Documentos
- [x] Relatório de inadimplência com devedores
- [x] Relatório de arrecadação mensal/anual
- [x] Geração de recibos em PDF
- [x] Declaração de regularidade automática

### 🎨 Interface do Usuário
- [x] Design responsivo (mobile-first)
- [x] Dashboards específicos por tipo de usuário
- [x] Componentes reutilizáveis (Shadcn/ui)
- [x] Feedback visual de operações
- [x] Busca e filtros em tabelas

---

## 🛠️ Tecnologias

### Backend
- **FastAPI** 0.122.0 - Framework web moderno e rápido
- **SQLModel** 0.0.27 - ORM baseado em SQLAlchemy e Pydantic
- **SQLite** - Banco de dados (desenvolvimento)
- **PyJWT** - Autenticação JWT
- **Passlib** - Hashing de senhas (bcrypt)
- **ReportLab** - Geração de PDFs
- **Uvicorn** - Servidor ASGI

### Frontend
- **React** 19.2.0 - Biblioteca UI
- **Vite** 7.2.4 - Build tool e dev server
- **TailwindCSS** 3.4.0 - Framework CSS utility-first
- **Axios** 1.13.2 - Cliente HTTP
- **Lucide React** - Ícones
- **Shadcn/ui** - Componentes UI (Radix UI)

### DevOps
- **Docker** - Containerização (opcional)
- **Git** - Controle de versão

---

## 🏗️ Arquitetura

```
avamud/
│
├── fastapi-avamud/              # Backend (API)
│   ├── app/
│   │   ├── core/                # Configurações
│   │   ├── db/                  # Database setup
│   │   ├── models/              # Modelos SQLModel
│   │   ├── schemas/             # Pydantic schemas (DTOs)
│   │   ├── routers/             # Endpoints da API
│   │   ├── services/            # Lógica de negócio
│   │   ├── repositories/        # Acesso a dados
│   │   ├── security/            # JWT, Auth, Hashing
│   │   └── patterns/            # Design Patterns (Observer, State)
│   ├── requirements.txt
│   ├── start.sh                 # Script de inicialização
│   └── stop.sh                  # Script de parada
│
└── frontend/                    # Frontend (React)
    ├── src/
    │   ├── components/          # Componentes React
    │   │   ├── ui/             # Componentes base (Shadcn)
    │   │   ├── LoginCard.jsx
    │   │   ├── MembroDashboard.jsx
    │   │   └── TesoureiroDashboard.jsx
    │   ├── services/            # Integração com API
    │   ├── hooks/               # Custom hooks
    │   ├── App.jsx              # Componente principal
    │   └── main.jsx             # Entry point
    ├── package.json
    └── vite.config.js
```

### Padrões de Projeto
- **Repository Pattern** - Abstração de acesso a dados
- **Service Layer** - Lógica de negócio isolada
- **Observer Pattern** - Sistema de notificações
- **State Pattern** - Gerenciamento de estados de pagamento
- **DTO Pattern** - Schemas Pydantic para validação

---

## 🚀 Instalação

### Pré-requisitos

- **Python** 3.11 ou superior
- **Node.js** 18 ou superior
- **npm** ou **yarn**
- **Git**

### 1. Clone o Repositório

```bash
git clone https://github.com/cm0420/fastapi-avamud.git
cd fastapi-avamud
```

### 2. Configure o Backend

```bash
# Entre no diretório do backend
cd fastapi-avamud

# Crie um ambiente virtual
python3 -m venv .venv

# Ative o ambiente virtual
# Linux/Mac:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt

# Crie o arquivo .env (veja seção Configuração)
cp .env.example .env
```

### 3. Configure o Frontend

```bash
# Entre no diretório do frontend
cd ../frontend

# Instale as dependências
npm install

# Crie o arquivo .env (veja seção Configuração)
cp .env.example .env
```

---

## ⚙️ Configuração

### Backend (.env)

Crie o arquivo `fastapi-avamud/.env`:

```env
# Database
DATABASE_URL=sqlite:///./avamud_dev.db

# JWT
JWT_SECRET_KEY=seu-segredo-super-secreto-aqui-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=43200

# Para produção com MySQL:
# DATABASE_URL=mysql+pymysql://usuario:senha@localhost:3306/avamud
```

### Frontend (.env)

Crie o arquivo `frontend/.env`:

```env
# API URL
VITE_API_URL=http://localhost:8080
```

---

## 🎯 Uso

### Iniciando o Backend

**Opção 1: Script automático (recomendado)**
```bash
cd fastapi-avamud
./start.sh
```

**Opção 2: Manual**
```bash
cd fastapi-avamud
source ../.venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
```

O backend estará disponível em: `http://localhost:8080`
- Documentação interativa: `http://localhost:8080/docs`
- Documentação alternativa: `http://localhost:8080/redoc`

### Iniciando o Frontend

**Desenvolvimento:**
```bash
cd frontend
npm run dev
```

O frontend estará disponível em: `http://localhost:5173`

**Build para produção:**
```bash
npm run build
```

Os arquivos serão gerados em `frontend/dist/` e podem ser servidos pelo backend através de `http://localhost:8080/`

### Parando o Backend

```bash
cd fastapi-avamud
./stop.sh
```

---

## 📡 API Endpoints

### Base URL
```
http://localhost:8080/api/v1
```

### Autenticação

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| POST | `/auth/login` | Login (retorna JWT) | ❌ |
| POST | `/auth/recover` | Solicita código de recuperação | ❌ |
| POST | `/auth/reset-password` | Redefine senha com código | ❌ |

### Usuários

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| GET | `/users/` | Lista todos os usuários | ✅ |
| POST | `/users/` | Cria novo usuário | ✅ |
| GET | `/users/{id}` | Busca usuário por ID | ✅ |
| PUT | `/users/{id}` | Atualiza usuário | ✅ |
| DELETE | `/users/{id}` | Inativa usuário | ✅ ADMIN |
| PATCH | `/users/{id}/reactivate` | Reativa usuário | ✅ ADMIN |

### Endereços

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| GET | `/addresses/` | Lista endereços do usuário | ✅ |
| POST | `/addresses/` | Cria novo endereço | ✅ |
| GET | `/addresses/{id}` | Busca endereço por ID | ✅ |
| PUT | `/addresses/{id}` | Atualiza endereço | ✅ |
| DELETE | `/addresses/{id}` | Deleta endereço | ✅ |

### Pagamentos

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| GET | `/payments/` | Lista pagamentos | ✅ |
| POST | `/payments/` | Cria novo pagamento | ✅ |
| GET | `/payments/{id}` | Busca pagamento por ID | ✅ |
| PUT | `/payments/{id}` | Atualiza pagamento | ✅ |
| DELETE | `/payments/{id}` | Deleta pagamento | ✅ ADMIN |
| POST | `/payments/{id}/comprovante` | Upload de comprovante | ✅ |
| POST | `/payments/{id}/validar` | Valida pagamento | ✅ TREASURER |
| GET | `/payments/{id}/history` | Histórico do pagamento | ✅ |
| POST | `/payments/generate-batch` | Gera mensalidades em lote | ✅ ADMIN |
| GET | `/payments/config` | Busca configuração | ✅ |
| PUT | `/payments/config` | Atualiza valor padrão | ✅ ADMIN |
| GET | `/payments/history` | Histórico completo | ✅ |

### Relatórios

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| GET | `/reports/inadimplencia` | Lista inadimplentes | ✅ |
| GET | `/reports/arrecadacao?ano=2025` | Arrecadação mensal | ✅ |

### Documentos

| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| GET | `/documents/receipt/{payment_id}` | Gera recibo PDF | ✅ |
| GET | `/documents/declaration/regularity` | Declaração de regularidade PDF | ✅ |

**Legenda:**
- ✅ Requer autenticação (token JWT)
- ❌ Público
- **ADMIN** - Apenas administradores
- **TREASURER** - Tesoureiros e administradores

---

## 🔑 Credenciais de Teste

Use estas credenciais para testar o sistema:

| Tipo | Login | Senha | Permissões |
|------|-------|-------|------------|
| 👑 **Administrador** | `admin` | `admin123` | Acesso total ao sistema |
| 💰 **Tesoureiro** | `tesoureiro` | `tesoureiro123` | Gerenciamento de pagamentos |
| 👤 **Membro** | `membro` | `membro123` | Visualização de dados próprios |

---

## 📦 Deploy

### Backend (Produção)

1. **Configure o banco de dados:**
```env
DATABASE_URL=mysql+pymysql://usuario:senha@host:3306/avamud
```

2. **Configure um servidor ASGI:**
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8080
```

3. **Ou use Docker:**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ ./app/
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

### Frontend (Produção)

1. **Build do frontend:**
```bash
cd frontend
npm run build
```

2. **Os arquivos em `dist/` podem ser:**
   - Servidos pelo backend FastAPI (já configurado)
   - Hospedados em Netlify, Vercel, etc.
   - Servidos por Nginx/Apache

**Exemplo Nginx:**
```nginx
server {
    listen 80;
    server_name seu-dominio.com;

    location / {
        root /caminho/para/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 🤝 Contribuindo

Contribuições são sempre bem-vindas! Siga estes passos:

1. **Fork o projeto**
2. **Crie uma branch para sua feature:**
   ```bash
   git checkout -b feature/MinhaFeature
   ```
3. **Commit suas mudanças:**
   ```bash
   git commit -m 'Adiciona MinhaFeature'
   ```
4. **Push para a branch:**
   ```bash
   git push origin feature/MinhaFeature
   ```
5. **Abra um Pull Request**

### Padrões de Código

- **Backend:** Siga PEP 8 e use type hints
- **Frontend:** Use ESLint e Prettier
- **Commits:** Use [Conventional Commits](https://www.conventionalcommits.org/)

---

## 📝 Documentação Adicional

- [QUICKSTART.md](fastapi-avamud/QUICKSTART.md) - Guia rápido de início
- [STATUS_BACKEND.md](fastapi-avamud/STATUS_BACKEND.md) - Status e funcionalidades do backend
- [INTEGRATION.md](fastapi-avamud/INTEGRATION.md) - Guia de integração frontend/backend
- [VISAO_GERAL.txt](fastapi-avamud/VISAO_GERAL.txt) - Visão geral do projeto

---

## 🐛 Problemas Conhecidos

- O sistema de upload de arquivos não está implementado (comprovantes são links/strings)
- Emails de recuperação de senha são simulados (sem SMTP configurado)
- Banco de dados SQLite é recomendado apenas para desenvolvimento

---

## 📜 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👥 Equipe

Desenvolvido com ❤️ por:
- **Backend:** Sistema FastAPI completo
- **Frontend:** Interface React moderna
- **Design:** TailwindCSS + Shadcn/ui

---

## 📞 Suporte

Para dúvidas ou problemas:
- Abra uma [Issue](https://github.com/cm0420/fastapi-avamud/issues)
- Entre em contato através do repositório

---

## 🌟 Agradecimentos

- [FastAPI](https://fastapi.tiangolo.com/) - Framework incrível
- [React](https://react.dev/) - Biblioteca UI poderosa
- [Shadcn/ui](https://ui.shadcn.com/) - Componentes elegantes
- [Lucide](https://lucide.dev/) - Ícones bonitos

---

<div align="center">

**⭐ Se este projeto foi útil, considere dar uma estrela!**

Made with ❤️ and ☕

</div>
