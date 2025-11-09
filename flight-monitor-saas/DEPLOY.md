# 🚀 Guia de Deploy - Flight Monitor SaaS

Este guia mostra como fazer deploy da aplicação em plataformas gratuitas para testes.

## 📋 Visão Geral

- **Backend**: Render.com (gratuito)
- **Frontend**: Vercel (gratuito)
- **Tempo estimado**: 15-20 minutos

---

## 1️⃣ Deploy do Backend (Render.com)

### Passo 1: Criar conta no Render
1. Acesse [render.com](https://render.com)
2. Crie uma conta gratuita (pode usar GitHub)

### Passo 2: Criar Web Service
1. No dashboard, clique em **"New +"** → **"Web Service"**
2. Conecte seu repositório GitHub
3. Selecione o repositório `audio`
4. Configure:
   - **Name**: `flight-monitor-api` (ou outro nome)
   - **Region**: Escolha a mais próxima (US East geralmente é mais rápido)
   - **Branch**: `claude/flight-price-monitoring-saas-011CUwXFRqGppQcxmpEawBe2`
   - **Root Directory**: `flight-monitor-saas/backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Passo 3: Configurar Variáveis de Ambiente
Em "Environment", adicione:
```
DATABASE_PATH=./flight_monitor.db
PYTHON_VERSION=3.11.6
```

### Passo 4: Deploy
1. Clique em **"Create Web Service"**
2. Aguarde o deploy (5-10 minutos)
3. Quando finalizar, você verá uma URL tipo: `https://flight-monitor-api.onrender.com`

### ✅ Testar Backend
Abra no navegador:
```
https://seu-app.onrender.com/health
```

Deve retornar:
```json
{
  "status": "healthy",
  "timestamp": "2024-11-09T...",
  "database": "connected"
}
```

---

## 2️⃣ Deploy do Frontend (Vercel)

### Passo 1: Criar conta no Vercel
1. Acesse [vercel.com](https://vercel.com)
2. Crie uma conta gratuita (use GitHub)

### Passo 2: Importar Projeto
1. No dashboard, clique em **"Add New..."** → **"Project"**
2. Selecione o repositório `audio`
3. Configure:
   - **Framework Preset**: `Vite`
   - **Root Directory**: `flight-monitor-saas/frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

### Passo 3: Configurar Variáveis de Ambiente
Em "Environment Variables", adicione:
```
VITE_API_URL=https://seu-backend.onrender.com
```

**IMPORTANTE**: Substitua `https://seu-backend.onrender.com` pela URL do seu backend do Passo 1!

### Passo 4: Deploy
1. Clique em **"Deploy"**
2. Aguarde o build (2-3 minutos)
3. Quando finalizar, você terá uma URL tipo: `https://flight-monitor.vercel.app`

### ✅ Testar Frontend
1. Abra a URL do Vercel no navegador
2. Teste buscando voos (ex: GRU → RIO)
3. Verifique se a análise de preços aparece

---

## 3️⃣ Alternativa: Deploy no Railway

### Backend no Railway

1. Acesse [railway.app](https://railway.app)
2. Crie conta gratuita
3. **New Project** → **Deploy from GitHub repo**
4. Selecione o repositório
5. Configure:
   - **Root Directory**: `flight-monitor-saas/backend`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Adicione variável de ambiente:
   ```
   DATABASE_PATH=./flight_monitor.db
   ```
7. Deploy automático!

URL gerada: `https://seu-app.railway.app`

---

## 4️⃣ Alternativa: Deploy no Netlify (Frontend)

### Frontend no Netlify

1. Acesse [netlify.com](https://netlify.com)
2. **Add new site** → **Import an existing project**
3. Conecte GitHub
4. Configure:
   - **Base directory**: `flight-monitor-saas/frontend`
   - **Build command**: `npm run build`
   - **Publish directory**: `flight-monitor-saas/frontend/dist`
5. Em **Site settings** → **Environment variables**:
   ```
   VITE_API_URL=https://seu-backend-url
   ```
6. Deploy!

---

## 🔧 Troubleshooting

### Backend não conecta ao banco de dados
**Problema**: Erro ao inicializar o banco

**Solução**:
1. No Render, vá em **Environment**
2. Adicione: `DATABASE_PATH=./flight_monitor.db`
3. Redeploy

### Frontend não consegue acessar o backend
**Problema**: Erro de CORS ou 404

**Solução**:
1. Verifique se a variável `VITE_API_URL` está correta
2. A URL deve ser sem barra no final: ✅ `https://api.com` ❌ `https://api.com/`
3. No Vercel, vá em **Settings** → **Environment Variables**
4. Edite e faça redeploy

### Backend demora muito para responder
**Problema**: Render free tier "dorme" após inatividade

**Solução**:
- Primeira requisição pode levar 30-60 segundos
- Depois fica rápido
- Para manter ativo 24/7, considere upgrade ou use um serviço de ping

### Build falha no frontend
**Problema**: Erro ao fazer build

**Solução**:
1. Verifique se `package.json` está correto
2. Certifique-se que `vite.config.js` existe
3. No Vercel, tente limpar cache e fazer redeploy

---

## 📊 Monitoramento

### Logs do Backend (Render)
1. No dashboard do Render
2. Clique no seu serviço
3. Aba **"Logs"** para ver em tempo real

### Logs do Frontend (Vercel)
1. No dashboard do Vercel
2. Clique no projeto
3. **"Deployments"** → Selecione o deploy → **"View Function Logs"**

---

## 🎯 Próximos Passos

Após o deploy:

1. **Teste Completo**
   - Busque vários voos
   - Verifique análises
   - Teste diferentes rotas

2. **Configure Custom Domain** (Opcional)
   - Render: Settings → Custom Domain
   - Vercel: Settings → Domains

3. **Monitore Uso**
   - Render free: 750 horas/mês
   - Vercel free: 100 GB bandwidth/mês

4. **Ative HTTPS**
   - Automático em ambas plataformas! ✅

---

## 💡 Dicas de Produção

Quando estiver pronto para produção:

### Segurança
- [ ] Adicione autenticação JWT
- [ ] Configure rate limiting
- [ ] Use variáveis de ambiente para secrets

### Performance
- [ ] Adicione cache no backend
- [ ] Otimize queries do banco
- [ ] Use CDN para assets

### Banco de Dados
- [ ] Migre para PostgreSQL (Render oferece free tier)
- [ ] Configure backups automáticos
- [ ] Adicione índices nas tabelas

### Monitoramento
- [ ] Configure alertas de erro
- [ ] Adicione analytics (Google Analytics, Plausible)
- [ ] Configure uptime monitoring (UptimeRobot)

---

## ❓ FAQ

**Q: Quanto custa?**
A: Totalmente GRÁTIS para testes! Render e Vercel têm planos gratuitos generosos.

**Q: Posso usar domínio próprio?**
A: Sim! Ambas plataformas suportam custom domains.

**Q: O banco de dados é persistente?**
A: No Render free tier, o SQLite persiste mas pode ser resetado. Para produção, use PostgreSQL.

**Q: Quantos usuários suporta?**
A: No free tier, suficiente para testes e MVPs (centenas de usuários simultâneos).

**Q: Como atualizar após mudanças?**
A: Basta fazer push para o GitHub! Deploy automático configurado.

---

## 🆘 Suporte

Se encontrar problemas:
1. Verifique os logs (Render ou Vercel)
2. Confira as variáveis de ambiente
3. Teste a API diretamente (Postman, curl)
4. Abra uma issue no GitHub

---

**Boa sorte com seu deploy! 🚀**
