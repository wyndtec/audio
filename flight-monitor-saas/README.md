# ✈️ Flight Monitor SaaS

**Plataforma Micro-SaaS de Monitoramento Inteligente de Passagens Aéreas**

Uma solução completa para rastreamento de preços de passagens aéreas com análise preditiva, recomendações de compra e sistema de alertas automáticos.

![Status](https://img.shields.io/badge/status-active-success)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.9+-blue)
![React](https://img.shields.io/badge/react-18.2+-blue)

## 🌟 Características Principais

### 📊 Análise Inteligente de Preços
- Algoritmo avançado de análise de tendências
- Classificação automática de preços (baixo, médio, alto)
- Cálculo de volatilidade e padrões de comportamento
- Detecção de tendências (alta, baixa, estável)

### 🎯 Recomendações Personalizadas
- Sistema de pontuação para melhor momento de compra
- Confiança calculada baseada em múltiplos fatores
- Alertas quando o preço está próximo ao mínimo histórico
- Análise comparativa com média e histórico

### 📈 Histórico e Visualização
- Gráficos interativos de evolução de preços
- Histórico completo dos últimos 30 dias
- Comparação entre companhias aéreas
- Estatísticas detalhadas de cada rota

### 🔔 Sistema de Alertas
- Notificações automáticas por email
- Definição de limites de preço personalizados
- Alertas quando detectado preço baixo
- Dashboard de alertas ativos

## 🏗️ Arquitetura

```
flight-monitor-saas/
├── backend/                 # API FastAPI
│   ├── main.py             # Servidor principal
│   ├── database.py         # Gerenciamento do banco de dados
│   ├── price_analyzer.py   # Algoritmos de análise
│   ├── flight_tracker.py   # Rastreamento de voos
│   ├── notifier.py         # Sistema de notificações
│   ├── scheduler.py        # Agendador de tarefas
│   ├── requirements.txt    # Dependências Python
│   └── .env.example        # Configurações de exemplo
│
├── frontend/               # Interface React
│   ├── src/
│   │   ├── components/    # Componentes React
│   │   ├── App.jsx        # Aplicação principal
│   │   └── main.jsx       # Entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── database/              # Banco de dados SQLite
│   └── flight_monitor.db
│
└── docs/                  # Documentação
    └── API.md
```

## 🚀 Tecnologias Utilizadas

### Backend
- **FastAPI** - Framework web moderno e rápido
- **SQLite** - Banco de dados leve e eficiente
- **NumPy & Pandas** - Análise de dados
- **Scikit-learn** - Machine Learning
- **Schedule** - Agendamento de tarefas

### Frontend
- **React 18** - Biblioteca UI
- **Vite** - Build tool
- **Axios** - Cliente HTTP
- **Recharts** - Visualização de dados

## 📦 Instalação e Configuração

### Pré-requisitos
- Python 3.9+
- Node.js 16+
- npm ou yarn

### 1. Clone o Repositório
```bash
git clone <repository-url>
cd flight-monitor-saas
```

### 2. Configure o Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# No Linux/Mac:
source venv/bin/activate
# No Windows:
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp .env.example .env
# Edite o arquivo .env com suas configurações
```

### 3. Configure o Frontend

```bash
cd ../frontend

# Instalar dependências
npm install
```

### 4. Iniciar os Serviços

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```
O backend estará disponível em `http://localhost:8000`

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```
O frontend estará disponível em `http://localhost:3000`

**Terminal 3 - Scheduler (Opcional):**
```bash
cd backend
python scheduler.py
```

## 📚 Documentação da API

### Endpoints Principais

#### `POST /routes/search`
Buscar voos e criar rota para monitoramento

**Request:**
```json
{
  "origin": "GRU",
  "destination": "RIO",
  "departure_date": "2024-12-25",
  "return_date": "2024-12-30",
  "passengers": 1
}
```

**Response:**
```json
{
  "route_id": 1,
  "flights": [...],
  "message": "Voos encontrados e salvos para análise"
}
```

#### `GET /routes/{route_id}/analysis`
Obter análise completa de preços

**Response:**
```json
{
  "route_id": 1,
  "current_price": 450.00,
  "avg_price": 520.00,
  "min_price": 420.00,
  "max_price": 680.00,
  "volatility": 12.5,
  "trend": "decreasing",
  "price_level": "low"
}
```

#### `GET /routes/{route_id}/recommendation`
Obter recomendação de compra

**Response:**
```json
{
  "recommendation": "buy_now",
  "should_buy": true,
  "confidence": 0.85,
  "message": "Excelente momento para comprar!",
  "reasons": [
    "Preço atual está abaixo da média histórica",
    "Tendência de queda nos preços"
  ]
}
```

#### `POST /monitors`
Criar monitor de preços

**Request:**
```json
{
  "route_id": 1,
  "email": "user@example.com",
  "price_threshold": 400.00
}
```

#### `GET /stats/global`
Estatísticas globais da plataforma

## 🧠 Como Funciona a Análise

### 1. Coleta de Dados
- Preços são coletados e armazenados no banco de dados
- Histórico mantido por 90 dias
- Atualização automática a cada hora (configurável)

### 2. Análise Estatística
```python
# Métricas calculadas:
- Média (avg_price)
- Mediana (median_price)
- Mínimo/Máximo (min_price, max_price)
- Desvio Padrão (std_dev)
- Volatilidade (volatility)
```

### 3. Detecção de Tendências
- Regressão linear para identificar direção
- Classificação: increasing, decreasing, stable

### 4. Sistema de Pontuação
```
Score = base_score
+ (preço_baixo ? +40 : preço_alto ? -30 : 0)
+ (tendência_queda ? +20 : tendência_alta ? -20 : 0)
+ (próximo_mínimo ? +30 : distante_mínimo ? -20 : 0)
+ (volatilidade_alta ? -10 : 0)

Confiança = min(max(score, 0), 100) / 100
```

### 5. Recomendações
- **buy_now** (score ≥ 50): Compre agora!
- **consider_buying** (score ≥ 20): Bom momento
- **monitor** (score ≥ -10): Continue monitorando
- **wait** (score < -10): Aguarde melhores preços

## 🔧 Configurações Avançadas

### Variáveis de Ambiente (.env)

```env
# API
API_HOST=0.0.0.0
API_PORT=8000

# Database
DATABASE_PATH=../database/flight_monitor.db

# Email Notifications
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password

# Scheduler
UPDATE_INTERVAL_MINUTES=60
MAX_ROUTES_PER_USER=10
```

### Integração com APIs Reais

O sistema usa dados simulados por padrão. Para integrar com APIs reais:

1. **Skyscanner API**
```python
# Em flight_tracker.py, substituir método search_flights
import requests

SKYSCANNER_API_KEY = "your_key"
url = f"https://partners.api.skyscanner.net/..."
```

2. **Amadeus API**
```python
from amadeus import Client

amadeus = Client(
    client_id='YOUR_API_KEY',
    client_secret='YOUR_API_SECRET'
)
```

## 📊 Modelo de Dados

### Tabelas do Banco de Dados

#### routes
```sql
CREATE TABLE routes (
    id INTEGER PRIMARY KEY,
    origin TEXT NOT NULL,
    destination TEXT NOT NULL,
    departure_date TEXT NOT NULL,
    return_date TEXT,
    created_at TIMESTAMP,
    last_checked TIMESTAMP
);
```

#### price_history
```sql
CREATE TABLE price_history (
    id INTEGER PRIMARY KEY,
    route_id INTEGER,
    price REAL NOT NULL,
    airline TEXT,
    checked_at TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES routes (id)
);
```

#### monitors
```sql
CREATE TABLE monitors (
    id INTEGER PRIMARY KEY,
    route_id INTEGER,
    email TEXT NOT NULL,
    price_threshold REAL,
    active INTEGER DEFAULT 1,
    created_at TIMESTAMP,
    FOREIGN KEY (route_id) REFERENCES routes (id)
);
```

## 🎨 Customização do Frontend

### Temas e Cores
As cores principais estão definidas em `frontend/src/index.css`:

```css
:root {
  --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  --success-color: #10b981;
  --warning-color: #f59e0b;
  --danger-color: #ef4444;
}
```

## 🚀 Deploy

### Backend (Railway/Heroku)
```bash
# Procfile
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

### Frontend (Vercel/Netlify)
```bash
npm run build
# Deploy pasta dist/
```

## 📈 Roadmap Futuro

- [ ] Integração com APIs reais de voos
- [ ] Autenticação de usuários (JWT)
- [ ] Dashboard administrativo
- [ ] Notificações push/SMS
- [ ] App mobile (React Native)
- [ ] Machine Learning avançado para previsões
- [ ] Suporte a múltiplas moedas
- [ ] Comparação de hotéis e pacotes
- [ ] Sistema de cashback/recompensas

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👤 Autor

**Flight Monitor Team**

- GitHub: [@your-username](https://github.com/your-username)
- Email: contact@flightmonitor.com

## 🙏 Agradecimentos

- FastAPI pela excelente framework
- React pela biblioteca UI
- Comunidade open-source

---

**Feito com ❤️ para ajudar viajantes a economizar**
