# 📖 Documentação Completa da API

## Base URL
```
http://localhost:8000
```

## Autenticação
Atualmente a API é aberta. Em produção, implementar autenticação JWT.

---

## Endpoints

### 1. Health Check

#### `GET /health`
Verificar status da API

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-11-09T10:30:00",
  "database": "connected"
}
```

---

### 2. Busca e Rotas

#### `POST /routes/search`
Buscar voos disponíveis e criar rota

**Request Body:**
```json
{
  "origin": "GRU",           // Código IATA do aeroporto de origem
  "destination": "RIO",      // Código IATA do destino
  "departure_date": "2024-12-25",  // Data de ida (YYYY-MM-DD)
  "return_date": "2024-12-30",     // Data de volta (opcional)
  "passengers": 1            // Número de passageiros
}
```

**Response:**
```json
{
  "route_id": 1,
  "flights": [
    {
      "airline": "GOL",
      "price": 450.00,
      "departure_time": "08:00",
      "arrival_time": "09:30",
      "duration": "1h30m",
      "stops": 0,
      "available_seats": 25,
      "flight_number": "GOL1234"
    }
  ],
  "message": "Voos encontrados e salvos para análise"
}
```

**Códigos de Resposta:**
- `200` - Sucesso
- `500` - Erro interno

---

### 3. Análise de Preços

#### `GET /routes/{route_id}/analysis`
Obter análise completa de preços de uma rota

**Parameters:**
- `route_id` (path) - ID da rota

**Response:**
```json
{
  "route_id": 1,
  "current_price": 450.00,
  "avg_price": 520.00,
  "median_price": 510.00,
  "min_price": 420.00,
  "max_price": 680.00,
  "std_dev": 65.5,
  "volatility": 12.5,
  "trend": "decreasing",
  "price_level": "low",
  "samples": 45,
  "analyzed_at": "2024-11-09T10:30:00"
}
```

**Valores de `trend`:**
- `increasing` - Preços em alta
- `decreasing` - Preços em queda
- `stable` - Preços estáveis

**Valores de `price_level`:**
- `low` - Preço abaixo do percentil 25
- `medium` - Preço entre percentis 25-75
- `high` - Preço acima do percentil 75

**Códigos de Resposta:**
- `200` - Sucesso
- `404` - Rota não encontrada
- `500` - Erro interno

---

#### `GET /routes/{route_id}/recommendation`
Obter recomendação inteligente de compra

**Parameters:**
- `route_id` (path) - ID da rota

**Response:**
```json
{
  "recommendation": "buy_now",
  "should_buy": true,
  "confidence": 0.85,
  "message": "Excelente momento para comprar!",
  "reasons": [
    "Preço atual está abaixo da média histórica",
    "Tendência de queda nos preços",
    "Preço próximo ao mínimo histórico (R$ 420.00)"
  ],
  "score": 70,
  "current_price": 450.00,
  "avg_price": 520.00,
  "min_price": 420.00,
  "savings_vs_avg": 70.00,
  "price_level": "low",
  "trend": "decreasing",
  "volatility": 12.5
}
```

**Valores de `recommendation`:**
- `buy_now` - Compre imediatamente
- `consider_buying` - Bom momento para comprar
- `monitor` - Continue monitorando
- `wait` - Aguarde preços melhores

---

#### `GET /routes/{route_id}/history`
Obter histórico de preços

**Parameters:**
- `route_id` (path) - ID da rota
- `days` (query, opcional) - Número de dias (padrão: 30)

**Response:**
```json
{
  "route_id": 1,
  "history": [
    {
      "price": 450.00,
      "airline": "GOL",
      "checked_at": "2024-11-09T10:00:00"
    }
  ],
  "days": 30
}
```

---

### 4. Monitoramento e Alertas

#### `POST /monitors`
Criar monitor de preços com alertas

**Request Body:**
```json
{
  "route_id": 1,
  "email": "user@example.com",
  "price_threshold": 400.00  // Opcional - receber alerta quando preço cair abaixo
}
```

**Response:**
```json
{
  "monitor_id": 1,
  "message": "Monitor criado com sucesso",
  "details": {
    "route_id": 1,
    "email": "user@example.com",
    "price_threshold": 400.00
  }
}
```

---

#### `GET /monitors/{monitor_id}`
Obter detalhes de um monitor

**Parameters:**
- `monitor_id` (path) - ID do monitor

**Response:**
```json
{
  "id": 1,
  "route_id": 1,
  "email": "user@example.com",
  "price_threshold": 400.00,
  "active": 1,
  "created_at": "2024-11-09T09:00:00",
  "origin": "GRU",
  "destination": "RIO",
  "departure_date": "2024-12-25"
}
```

---

### 5. Estatísticas

#### `GET /stats/global`
Obter estatísticas globais da plataforma

**Response:**
```json
{
  "total_routes": 150,
  "total_monitors": 45,
  "total_prices_tracked": 2340,
  "active_alerts": 45,
  "last_update": "2024-11-09T10:30:00"
}
```

---

#### `GET /routes/popular`
Obter rotas mais populares

**Parameters:**
- `limit` (query, opcional) - Número de rotas (padrão: 10)

**Response:**
```json
{
  "popular_routes": [
    {
      "origin": "GRU",
      "destination": "RIO",
      "search_count": 45,
      "min_price": 420.00,
      "avg_price": 520.00
    }
  ]
}
```

---

## Códigos de Aeroportos (IATA)

### Principais Aeroportos Brasileiros

| Código | Cidade | Aeroporto |
|--------|--------|-----------|
| GRU | São Paulo | Guarulhos |
| CGH | São Paulo | Congonhas |
| GIG | Rio de Janeiro | Galeão |
| SDU | Rio de Janeiro | Santos Dumont |
| BSB | Brasília | Presidente Juscelino Kubitschek |
| CNF | Belo Horizonte | Confins |
| SSA | Salvador | Deputado Luís Eduardo Magalhães |
| FOR | Fortaleza | Pinto Martins |
| REC | Recife | Guararapes |
| CWB | Curitiba | Afonso Pena |
| POA | Porto Alegre | Salgado Filho |
| MAO | Manaus | Eduardo Gomes |

---

## Códigos de Erro

### HTTP Status Codes

- `200` - OK - Requisição bem-sucedida
- `201` - Created - Recurso criado com sucesso
- `400` - Bad Request - Dados inválidos
- `404` - Not Found - Recurso não encontrado
- `500` - Internal Server Error - Erro no servidor

### Formato de Erro

```json
{
  "detail": "Mensagem de erro descritiva"
}
```

---

## Rate Limiting

Atualmente não há limite de requisições. Em produção, implementar:

- 100 requisições por minuto por IP
- 1000 requisições por hora por usuário autenticado

---

## Webhooks (Futuro)

### POST /webhooks/price-alert
Receber notificações de alteração de preço

```json
{
  "event": "price_drop",
  "route_id": 1,
  "old_price": 500.00,
  "new_price": 450.00,
  "timestamp": "2024-11-09T10:30:00"
}
```

---

## Exemplos de Uso

### Python
```python
import requests

# Buscar voos
response = requests.post('http://localhost:8000/routes/search', json={
    "origin": "GRU",
    "destination": "RIO",
    "departure_date": "2024-12-25",
    "passengers": 1
})

data = response.json()
route_id = data['route_id']

# Obter recomendação
rec_response = requests.get(f'http://localhost:8000/routes/{route_id}/recommendation')
recommendation = rec_response.json()

print(f"Recomendação: {recommendation['message']}")
print(f"Confiança: {recommendation['confidence'] * 100}%")
```

### JavaScript
```javascript
// Buscar voos
const searchFlights = async () => {
  const response = await fetch('http://localhost:8000/routes/search', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      origin: 'GRU',
      destination: 'RIO',
      departure_date: '2024-12-25',
      passengers: 1
    })
  });

  const data = await response.json();
  return data;
};

// Criar monitor
const createMonitor = async (routeId, email) => {
  const response = await fetch('http://localhost:8000/monitors', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      route_id: routeId,
      email: email,
      price_threshold: 400.00
    })
  });

  return await response.json();
};
```

### cURL
```bash
# Buscar voos
curl -X POST http://localhost:8000/routes/search \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "GRU",
    "destination": "RIO",
    "departure_date": "2024-12-25",
    "passengers": 1
  }'

# Obter recomendação
curl http://localhost:8000/routes/1/recommendation
```

---

## Versionamento

API Version: `1.0.0`

Futuras versões serão disponibilizadas em:
- `/v2/routes/search`
- etc.

---

## Suporte

Para suporte e dúvidas:
- Email: support@flightmonitor.com
- GitHub Issues: [Link do repositório]
- Documentação: http://localhost:8000/docs (Swagger UI)
