from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime, timedelta
from typing import List, Optional
import uvicorn

from database import Database
from price_analyzer import PriceAnalyzer
from flight_tracker import FlightTracker

app = FastAPI(
    title="Flight Price Monitor SaaS",
    description="Plataforma de monitoramento inteligente de preços de passagens aéreas",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar componentes
db = Database()
analyzer = PriceAnalyzer(db)
tracker = FlightTracker(db, analyzer)

# Modelos Pydantic
class FlightRoute(BaseModel):
    origin: str
    destination: str
    departure_date: str
    return_date: Optional[str] = None
    passengers: int = 1

class FlightMonitor(BaseModel):
    route_id: int
    email: str
    price_threshold: Optional[float] = None

class PriceAlert(BaseModel):
    route_id: int
    current_price: float
    recommendation: str
    confidence: float

@app.on_event("startup")
async def startup_event():
    """Inicializar banco de dados na inicialização"""
    db.init_db()
    print("✈️  Flight Monitor SaaS iniciado com sucesso!")

@app.get("/")
async def root():
    return {
        "message": "Flight Price Monitor SaaS API",
        "status": "active",
        "version": "1.0.0"
    }

@app.post("/routes/search")
async def search_flights(route: FlightRoute, background_tasks: BackgroundTasks):
    """Buscar voos e salvar no histórico"""
    try:
        # Buscar preços atuais
        flights = await tracker.search_flights(
            origin=route.origin,
            destination=route.destination,
            departure_date=route.departure_date,
            return_date=route.return_date,
            passengers=route.passengers
        )

        # Salvar no banco de dados
        route_id = db.save_route(
            origin=route.origin,
            destination=route.destination,
            departure_date=route.departure_date,
            return_date=route.return_date
        )

        # Salvar preços no histórico
        for flight in flights:
            db.save_price(route_id, flight['price'], flight.get('airline', 'Unknown'))

        # Analisar preços em background
        background_tasks.add_task(analyzer.analyze_route, route_id)

        return {
            "route_id": route_id,
            "flights": flights,
            "message": "Voos encontrados e salvos para análise"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/routes/{route_id}/analysis")
async def get_price_analysis(route_id: int):
    """Obter análise completa de preços de uma rota"""
    try:
        analysis = analyzer.get_route_analysis(route_id)

        if not analysis:
            raise HTTPException(status_code=404, detail="Rota não encontrada")

        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/routes/{route_id}/recommendation")
async def get_buy_recommendation(route_id: int):
    """Obter recomendação de compra baseada em análise de preços"""
    try:
        recommendation = analyzer.get_buy_recommendation(route_id)

        if not recommendation:
            raise HTTPException(status_code=404, detail="Dados insuficientes para análise")

        return recommendation
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/routes/{route_id}/history")
async def get_price_history(route_id: int, days: int = 30):
    """Obter histórico de preços de uma rota"""
    try:
        history = db.get_price_history(route_id, days)

        return {
            "route_id": route_id,
            "history": history,
            "days": days
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/monitors")
async def create_monitor(monitor: FlightMonitor):
    """Criar monitor de preços com alertas"""
    try:
        monitor_id = db.create_monitor(
            route_id=monitor.route_id,
            email=monitor.email,
            price_threshold=monitor.price_threshold
        )

        return {
            "monitor_id": monitor_id,
            "message": "Monitor criado com sucesso",
            "details": monitor.dict()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/monitors/{monitor_id}")
async def get_monitor(monitor_id: int):
    """Obter detalhes de um monitor"""
    try:
        monitor = db.get_monitor(monitor_id)

        if not monitor:
            raise HTTPException(status_code=404, detail="Monitor não encontrado")

        return monitor
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats/global")
async def get_global_stats():
    """Obter estatísticas globais da plataforma"""
    try:
        stats = {
            "total_routes": db.count_routes(),
            "total_monitors": db.count_monitors(),
            "total_prices_tracked": db.count_prices(),
            "active_alerts": db.count_active_alerts(),
            "last_update": datetime.now().isoformat()
        }

        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/routes/popular")
async def get_popular_routes(limit: int = 10):
    """Obter rotas mais populares"""
    try:
        routes = db.get_popular_routes(limit)
        return {"popular_routes": routes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Verificar saúde da API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "database": "connected"
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
