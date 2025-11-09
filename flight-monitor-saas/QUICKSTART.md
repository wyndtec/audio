# ⚡ Quick Start - Flight Monitor SaaS

Guia rápido para rodar localmente e fazer deploy.

## 🏃 Rodar Localmente (5 minutos)

### Backend

```bash
cd flight-monitor-saas/backend

# Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Instalar dependências
pip install -r requirements.txt

# Rodar servidor
python main.py
```

✅ Backend rodando em: http://localhost:8000

### Frontend

```bash
cd flight-monitor-saas/frontend

# Instalar dependências
npm install

# Rodar dev server
npm run dev
```

✅ Frontend rodando em: http://localhost:3000

---

## 🚀 Deploy Online (15 minutos)

### 1. Backend no Render.com

1. Acesse [render.com](https://render.com) e crie conta
2. **New +** → **Web Service**
3. Conecte seu GitHub
4. Configure:
   - **Root Directory**: `flight-monitor-saas/backend`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. **Create Web Service**
6. Copie a URL gerada (ex: `https://flight-monitor-api.onrender.com`)

### 2. Frontend no Vercel

1. Acesse [vercel.com](https://vercel.com) e crie conta
2. **Add New** → **Project**
3. Selecione seu repositório
4. Configure:
   - **Root Directory**: `flight-monitor-saas/frontend`
   - **Framework**: Vite
5. Adicione variável de ambiente:
   ```
   VITE_API_URL=https://sua-url-do-render.onrender.com
   ```
6. **Deploy**
7. Pronto! Acesse a URL gerada

---

## 🧪 Testar

### Backend
```bash
curl https://sua-url.onrender.com/health
```

### Frontend
1. Abra a URL do Vercel
2. Busque voos: GRU → RIO
3. Veja a análise e recomendações

---

## 📚 Próximos Passos

- Leia o [README.md](README.md) completo
- Consulte o [DEPLOY.md](DEPLOY.md) para detalhes
- Veja a documentação da API em [docs/API.md](docs/API.md)

---

**Dúvidas?** Abra uma issue no GitHub!
