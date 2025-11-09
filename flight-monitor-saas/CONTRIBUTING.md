# Guia de Contribuição

Obrigado por considerar contribuir com o Flight Monitor SaaS! 🎉

## Como Contribuir

### Reportar Bugs

1. Verifique se o bug já foi reportado nas [Issues](../../issues)
2. Se não, crie uma nova issue com:
   - Título claro e descritivo
   - Passos detalhados para reproduzir
   - Comportamento esperado vs atual
   - Screenshots se aplicável
   - Ambiente (OS, versões, etc)

### Sugerir Melhorias

1. Verifique se já existe uma issue similar
2. Crie uma issue descrevendo:
   - O problema que a feature resolve
   - Solução proposta
   - Alternativas consideradas

### Pull Requests

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/AmazingFeature`)
3. Faça suas alterações
4. Commit com mensagens claras (`git commit -m 'Add some AmazingFeature'`)
5. Push para a branch (`git push origin feature/AmazingFeature`)
6. Abra um Pull Request

## Padrões de Código

### Python (Backend)

```python
# Use type hints
def get_price_analysis(route_id: int) -> Dict[str, Any]:
    pass

# Docstrings
def calculate_volatility(prices: List[float]) -> float:
    """
    Calcular volatilidade dos preços.

    Args:
        prices: Lista de preços

    Returns:
        Volatilidade em percentual
    """
    pass

# Nomes descritivos
# Bom
user_email = "user@example.com"
# Ruim
e = "user@example.com"
```

### JavaScript/React (Frontend)

```javascript
// Use const/let, nunca var
const apiUrl = 'http://localhost:8000'

// Componentes funcionais com hooks
function PriceAnalysis({ analysis }) {
  const [loading, setLoading] = useState(false)

  return (
    <div>...</div>
  )
}

// Nomes descritivos
// Bom
const fetchFlightData = async () => {}
// Ruim
const f = async () => {}
```

## Testes

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## Commit Messages

Use mensagens claras e descritivas:

```
feat: adicionar filtro por companhia aérea
fix: corrigir cálculo de volatilidade
docs: atualizar README com instruções Docker
style: formatar código com black
refactor: simplificar lógica de recomendação
test: adicionar testes para price_analyzer
```

## Code Review

Todo PR será revisado para:
- Qualidade do código
- Testes adequados
- Documentação atualizada
- Compatibilidade

## Dúvidas?

Abra uma issue ou entre em contato!
