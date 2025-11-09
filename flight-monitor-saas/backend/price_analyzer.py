import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from database import Database

class PriceAnalyzer:
    """Analisador avançado de preços de passagens aéreas"""

    def __init__(self, database: Database):
        self.db = database

    def analyze_route(self, route_id: int) -> Dict:
        """Analisar preços de uma rota específica"""
        # Obter histórico de preços
        history = self.db.get_price_history(route_id, days=90)

        if not history or len(history) < 2:
            return {
                "error": "Dados insuficientes para análise",
                "message": "Aguarde mais coletas de preços"
            }

        # Extrair preços
        prices = [h['price'] for h in history]
        dates = [h['checked_at'] for h in history]

        # Calcular estatísticas
        analysis = {
            "route_id": route_id,
            "current_price": prices[0],
            "avg_price": np.mean(prices),
            "median_price": np.median(prices),
            "min_price": np.min(prices),
            "max_price": np.max(prices),
            "std_dev": np.std(prices),
            "volatility": self._calculate_volatility(prices),
            "trend": self._detect_trend(prices),
            "price_level": self._classify_price_level(prices[0], prices),
            "samples": len(prices),
            "analyzed_at": datetime.now().isoformat()
        }

        # Salvar análise no banco
        self.db.save_analysis(route_id, analysis)

        return analysis

    def _calculate_volatility(self, prices: List[float]) -> float:
        """Calcular volatilidade dos preços"""
        if len(prices) < 2:
            return 0.0

        returns = np.diff(prices) / prices[:-1]
        volatility = np.std(returns) * 100
        return round(volatility, 2)

    def _detect_trend(self, prices: List[float]) -> str:
        """Detectar tendência de preços"""
        if len(prices) < 3:
            return "stable"

        # Usar regressão linear simples
        x = np.arange(len(prices))
        coefficients = np.polyfit(x, prices, 1)
        slope = coefficients[0]

        # Classificar tendência
        threshold = np.std(prices) * 0.1

        if slope > threshold:
            return "increasing"
        elif slope < -threshold:
            return "decreasing"
        else:
            return "stable"

    def _classify_price_level(self, current_price: float, historical_prices: List[float]) -> str:
        """Classificar nível do preço atual (baixo, médio, alto)"""
        if len(historical_prices) < 5:
            return "insufficient_data"

        percentile_25 = np.percentile(historical_prices, 25)
        percentile_75 = np.percentile(historical_prices, 75)

        if current_price <= percentile_25:
            return "low"
        elif current_price >= percentile_75:
            return "high"
        else:
            return "medium"

    def get_route_analysis(self, route_id: int) -> Optional[Dict]:
        """Obter análise completa de uma rota"""
        # Tentar obter análise salva
        analysis = self.db.get_latest_analysis(route_id)

        if not analysis:
            # Se não houver, fazer nova análise
            analysis = self.analyze_route(route_id)

        return analysis

    def get_buy_recommendation(self, route_id: int) -> Dict:
        """Obter recomendação de compra baseada em análise"""
        analysis = self.get_route_analysis(route_id)

        if not analysis or "error" in analysis:
            return {
                "recommendation": "wait",
                "confidence": 0.0,
                "reason": "Dados insuficientes para recomendação",
                "should_buy": False
            }

        # Fatores para recomendação
        price_level = analysis.get('price_level', 'medium')
        trend = analysis.get('trend', 'stable')
        volatility = analysis.get('volatility', 0)
        current_price = analysis.get('current_price', 0)
        avg_price = analysis.get('avg_price', 0)
        min_price = analysis.get('min_price', 0)

        # Calcular pontuação
        score = 0
        reasons = []

        # Analisar nível de preço
        if price_level == "low":
            score += 40
            reasons.append("Preço atual está abaixo da média histórica")
        elif price_level == "high":
            score -= 30
            reasons.append("Preço atual está acima da média histórica")

        # Analisar tendência
        if trend == "decreasing":
            score += 20
            reasons.append("Tendência de queda nos preços")
        elif trend == "increasing":
            score -= 20
            reasons.append("Tendência de alta nos preços")

        # Analisar proximidade do preço mínimo
        if min_price > 0:
            proximity_to_min = (current_price - min_price) / min_price
            if proximity_to_min < 0.1:  # Menos de 10% acima do mínimo
                score += 30
                reasons.append(f"Preço próximo ao mínimo histórico (R$ {min_price:.2f})")
            elif proximity_to_min > 0.5:  # Mais de 50% acima do mínimo
                score -= 20
                reasons.append(f"Preço significativamente acima do mínimo histórico")

        # Analisar volatilidade
        if volatility < 5:
            reasons.append("Baixa volatilidade - preços estáveis")
        elif volatility > 15:
            score -= 10
            reasons.append("Alta volatilidade - preços instáveis")

        # Calcular confiança
        confidence = min(max(score, 0), 100) / 100

        # Determinar recomendação
        if score >= 50:
            recommendation = "buy_now"
            should_buy = True
            message = "Excelente momento para comprar!"
        elif score >= 20:
            recommendation = "consider_buying"
            should_buy = True
            message = "Bom momento para comprar"
        elif score >= -10:
            recommendation = "monitor"
            should_buy = False
            message = "Continue monitorando os preços"
        else:
            recommendation = "wait"
            should_buy = False
            message = "Aguarde por preços melhores"

        return {
            "recommendation": recommendation,
            "should_buy": should_buy,
            "confidence": round(confidence, 2),
            "message": message,
            "reasons": reasons,
            "score": score,
            "current_price": current_price,
            "avg_price": round(avg_price, 2),
            "min_price": min_price,
            "savings_vs_avg": round(avg_price - current_price, 2),
            "price_level": price_level,
            "trend": trend,
            "volatility": volatility
        }

    def predict_future_prices(self, route_id: int, days_ahead: int = 7) -> Dict:
        """Prever preços futuros usando modelo simples"""
        history = self.db.get_price_history(route_id, days=30)

        if len(history) < 7:
            return {"error": "Dados insuficientes para previsão"}

        prices = [h['price'] for h in history]

        # Usar média móvel simples para previsão
        moving_avg = np.mean(prices[:7])
        trend = self._detect_trend(prices)

        # Ajustar previsão baseada na tendência
        if trend == "increasing":
            adjustment = 1.05  # 5% de aumento
        elif trend == "decreasing":
            adjustment = 0.95  # 5% de redução
        else:
            adjustment = 1.0

        predicted_price = moving_avg * adjustment

        return {
            "predicted_price": round(predicted_price, 2),
            "days_ahead": days_ahead,
            "confidence": 0.7,
            "trend": trend,
            "message": f"Previsão baseada em {len(prices)} amostras"
        }
