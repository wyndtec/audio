import random
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import asyncio
from database import Database
from price_analyzer import PriceAnalyzer

class FlightTracker:
    """
    Rastreador de voos e preços

    NOTA: Esta versão usa dados simulados para demonstração.
    Em produção, integrar com APIs reais como:
    - Skyscanner API
    - Amadeus API
    - Google Flights API
    - Kiwi.com API
    """

    def __init__(self, database: Database, analyzer: PriceAnalyzer):
        self.db = database
        self.analyzer = analyzer

        # Simulação de companhias aéreas brasileiras
        self.airlines = [
            "GOL", "LATAM", "Azul", "Avianca", "Voepass"
        ]

        # Aeroportos principais (códigos IATA)
        self.airports = {
            "GRU": "São Paulo (Guarulhos)",
            "CGH": "São Paulo (Congonhas)",
            "GIG": "Rio de Janeiro (Galeão)",
            "SDU": "Rio de Janeiro (Santos Dumont)",
            "BSB": "Brasília",
            "CNF": "Belo Horizonte",
            "SSA": "Salvador",
            "FOR": "Fortaleza",
            "REC": "Recife",
            "CWB": "Curitiba",
            "POA": "Porto Alegre",
            "MAO": "Manaus"
        }

    async def search_flights(
        self,
        origin: str,
        destination: str,
        departure_date: str,
        return_date: Optional[str] = None,
        passengers: int = 1
    ) -> List[Dict]:
        """
        Buscar voos disponíveis

        NOTA: Implementação com dados simulados.
        Em produção, substituir por chamadas a APIs reais.
        """

        # Simular delay de API
        await asyncio.sleep(0.5)

        # Calcular preço base baseado na distância e data
        base_price = self._calculate_base_price(origin, destination, departure_date)

        flights = []

        # Gerar voos simulados de diferentes companhias
        for airline in random.sample(self.airlines, k=random.randint(3, 5)):
            # Variação de preço por companhia
            price_variation = random.uniform(0.8, 1.4)
            price = base_price * price_variation

            # Adicionar variação por horário
            flight_times = self._generate_flight_times()

            for flight_time in flight_times[:random.randint(2, 4)]:
                flight_price = price * random.uniform(0.9, 1.2)

                flight = {
                    "airline": airline,
                    "price": round(flight_price, 2),
                    "departure_time": flight_time["departure"],
                    "arrival_time": flight_time["arrival"],
                    "duration": flight_time["duration"],
                    "stops": random.choice([0, 0, 0, 1]),  # Maioria sem escalas
                    "available_seats": random.randint(5, 50),
                    "flight_number": f"{airline}{random.randint(1000, 9999)}"
                }

                flights.append(flight)

        # Ordenar por preço
        flights.sort(key=lambda x: x['price'])

        return flights

    def _calculate_base_price(self, origin: str, destination: str, departure_date: str) -> float:
        """Calcular preço base simulado"""
        # Preço base aleatório entre R$ 300 e R$ 1500
        base = random.uniform(300, 1500)

        # Ajustar por antecedência
        try:
            departure = datetime.strptime(departure_date, "%Y-%m-%d")
            days_ahead = (departure - datetime.now()).days

            if days_ahead < 7:
                base *= 1.5  # Última hora: +50%
            elif days_ahead < 15:
                base *= 1.2  # Menos de 2 semanas: +20%
            elif days_ahead > 60:
                base *= 0.85  # Mais de 2 meses: -15%
        except:
            pass

        # Adicionar variação sazonal
        month = datetime.now().month
        if month in [12, 1, 7]:  # Alta temporada
            base *= 1.3
        elif month in [3, 4, 5, 8, 9]:  # Baixa temporada
            base *= 0.9

        return base

    def _generate_flight_times(self) -> List[Dict]:
        """Gerar horários de voos simulados"""
        times = []

        # Horários típicos de voos
        departure_hours = [6, 8, 10, 12, 14, 16, 18, 20]

        for hour in random.sample(departure_hours, k=4):
            duration_minutes = random.randint(90, 300)
            arrival_hour = (hour + duration_minutes // 60) % 24
            arrival_minute = duration_minutes % 60

            times.append({
                "departure": f"{hour:02d}:{random.randint(0, 59):02d}",
                "arrival": f"{arrival_hour:02d}:{arrival_minute:02d}",
                "duration": f"{duration_minutes // 60}h{duration_minutes % 60:02d}m"
            })

        return times

    async def update_prices(self, route_id: int):
        """Atualizar preços de uma rota específica"""
        # Buscar informações da rota
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM routes WHERE id = ?', (route_id,))
        route = cursor.fetchone()
        conn.close()

        if not route:
            return {"error": "Rota não encontrada"}

        # Buscar novos preços
        flights = await self.search_flights(
            origin=route['origin'],
            destination=route['destination'],
            departure_date=route['departure_date'],
            return_date=route['return_date']
        )

        # Salvar preços atualizados
        for flight in flights:
            self.db.save_price(route_id, flight['price'], flight['airline'])

        # Executar nova análise
        analysis = self.analyzer.analyze_route(route_id)

        return {
            "route_id": route_id,
            "flights_found": len(flights),
            "lowest_price": min(f['price'] for f in flights),
            "analysis": analysis
        }

    def get_price_alerts(self, monitor_id: int, current_price: float) -> Dict:
        """Verificar se deve enviar alerta de preço"""
        monitor = self.db.get_monitor(monitor_id)

        if not monitor:
            return {"should_alert": False}

        # Verificar se preço está abaixo do threshold
        if monitor.get('price_threshold'):
            if current_price <= monitor['price_threshold']:
                return {
                    "should_alert": True,
                    "reason": f"Preço atual (R$ {current_price:.2f}) está abaixo do limite (R$ {monitor['price_threshold']:.2f})",
                    "price": current_price,
                    "threshold": monitor['price_threshold']
                }

        # Verificar se é um preço significativamente baixo
        analysis = self.analyzer.get_route_analysis(monitor['route_id'])
        if analysis and analysis.get('price_level') == 'low':
            return {
                "should_alert": True,
                "reason": "Preço atual está em nível baixo histórico",
                "price": current_price,
                "analysis": analysis
            }

        return {"should_alert": False}
