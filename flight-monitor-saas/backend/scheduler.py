import schedule
import time
import asyncio
from datetime import datetime
from database import Database
from price_analyzer import PriceAnalyzer
from flight_tracker import FlightTracker
from notifier import Notifier

class PriceMonitorScheduler:
    """Agendador para atualização automática de preços"""

    def __init__(self):
        self.db = Database()
        self.db.init_db()
        self.analyzer = PriceAnalyzer(self.db)
        self.tracker = FlightTracker(self.db, self.analyzer)
        self.notifier = Notifier(self.db)

    async def update_all_routes(self):
        """Atualizar preços de todas as rotas ativas"""
        print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Iniciando atualização de preços...")

        conn = self.db.get_connection()
        cursor = conn.cursor()

        # Buscar rotas com monitores ativos
        cursor.execute('''
            SELECT DISTINCT r.* FROM routes r
            JOIN monitors m ON r.id = m.route_id
            WHERE m.active = 1
        ''')

        routes = cursor.fetchall()
        conn.close()

        updated = 0
        for route in routes:
            try:
                result = await self.tracker.update_prices(route['id'])
                if 'error' not in result:
                    updated += 1
                    print(f"  ✓ Rota {route['origin']} → {route['destination']} atualizada")
            except Exception as e:
                print(f"  ✗ Erro ao atualizar rota {route['id']}: {e}")

        print(f"Atualização concluída: {updated}/{len(routes)} rotas atualizadas")

        # Verificar e enviar alertas
        alerts_result = self.notifier.check_and_send_alerts()
        print(f"Alertas enviados: {alerts_result['alerts_sent']}")

        return {
            "routes_updated": updated,
            "total_routes": len(routes),
            "alerts_sent": alerts_result['alerts_sent']
        }

    def start(self):
        """Iniciar agendador"""
        print("🚀 Iniciando Price Monitor Scheduler...")
        print("⏰ Atualizações programadas a cada 1 hora")

        # Agendar atualizações a cada hora
        schedule.every(1).hours.do(lambda: asyncio.run(self.update_all_routes()))

        # Executar imediatamente na inicialização
        asyncio.run(self.update_all_routes())

        # Loop principal
        while True:
            schedule.run_pending()
            time.sleep(60)  # Verificar a cada minuto

if __name__ == "__main__":
    scheduler = PriceMonitorScheduler()
    scheduler.start()
