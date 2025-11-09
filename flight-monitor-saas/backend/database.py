import sqlite3
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import json

class Database:
    def __init__(self, db_path: str = "../database/flight_monitor.db"):
        self.db_path = db_path

    def get_connection(self):
        """Criar conexão com o banco de dados"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        """Inicializar tabelas do banco de dados"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Tabela de rotas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS routes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                origin TEXT NOT NULL,
                destination TEXT NOT NULL,
                departure_date TEXT NOT NULL,
                return_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_checked TIMESTAMP
            )
        ''')

        # Tabela de histórico de preços
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                route_id INTEGER NOT NULL,
                price REAL NOT NULL,
                airline TEXT,
                checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (route_id) REFERENCES routes (id)
            )
        ''')

        # Tabela de análises
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS price_analysis (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                route_id INTEGER NOT NULL,
                avg_price REAL,
                min_price REAL,
                max_price REAL,
                current_price REAL,
                price_trend TEXT,
                volatility REAL,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (route_id) REFERENCES routes (id)
            )
        ''')

        # Tabela de monitores/alertas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS monitors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                route_id INTEGER NOT NULL,
                email TEXT NOT NULL,
                price_threshold REAL,
                active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (route_id) REFERENCES routes (id)
            )
        ''')

        # Tabela de alertas enviados
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                monitor_id INTEGER NOT NULL,
                price REAL NOT NULL,
                message TEXT,
                sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (monitor_id) REFERENCES monitors (id)
            )
        ''')

        conn.commit()
        conn.close()
        print("✓ Banco de dados inicializado com sucesso")

    def save_route(self, origin: str, destination: str, departure_date: str, return_date: Optional[str] = None) -> int:
        """Salvar uma rota no banco de dados"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO routes (origin, destination, departure_date, return_date, last_checked)
            VALUES (?, ?, ?, ?, ?)
        ''', (origin, destination, departure_date, return_date, datetime.now()))

        route_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return route_id

    def save_price(self, route_id: int, price: float, airline: str = None):
        """Salvar preço no histórico"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO price_history (route_id, price, airline)
            VALUES (?, ?, ?)
        ''', (route_id, price, airline))

        conn.commit()
        conn.close()

    def get_price_history(self, route_id: int, days: int = 30) -> List[Dict]:
        """Obter histórico de preços de uma rota"""
        conn = self.get_connection()
        cursor = conn.cursor()

        date_limit = datetime.now() - timedelta(days=days)

        cursor.execute('''
            SELECT price, airline, checked_at
            FROM price_history
            WHERE route_id = ? AND checked_at >= ?
            ORDER BY checked_at DESC
        ''', (route_id, date_limit))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def save_analysis(self, route_id: int, analysis: Dict):
        """Salvar análise de preços"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO price_analysis
            (route_id, avg_price, min_price, max_price, current_price, price_trend, volatility)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            route_id,
            analysis.get('avg_price'),
            analysis.get('min_price'),
            analysis.get('max_price'),
            analysis.get('current_price'),
            analysis.get('trend'),
            analysis.get('volatility')
        ))

        conn.commit()
        conn.close()

    def get_latest_analysis(self, route_id: int) -> Optional[Dict]:
        """Obter análise mais recente de uma rota"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT * FROM price_analysis
            WHERE route_id = ?
            ORDER BY analysis_date DESC
            LIMIT 1
        ''', (route_id,))

        row = cursor.fetchone()
        conn.close()

        return dict(row) if row else None

    def create_monitor(self, route_id: int, email: str, price_threshold: Optional[float] = None) -> int:
        """Criar monitor de preços"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO monitors (route_id, email, price_threshold)
            VALUES (?, ?, ?)
        ''', (route_id, email, price_threshold))

        monitor_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return monitor_id

    def get_monitor(self, monitor_id: int) -> Optional[Dict]:
        """Obter detalhes de um monitor"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT m.*, r.origin, r.destination, r.departure_date
            FROM monitors m
            JOIN routes r ON m.route_id = r.id
            WHERE m.id = ?
        ''', (monitor_id,))

        row = cursor.fetchone()
        conn.close()

        return dict(row) if row else None

    def count_routes(self) -> int:
        """Contar total de rotas"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM routes')
        result = cursor.fetchone()
        conn.close()
        return result['count']

    def count_monitors(self) -> int:
        """Contar total de monitores"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM monitors WHERE active = 1')
        result = cursor.fetchone()
        conn.close()
        return result['count']

    def count_prices(self) -> int:
        """Contar total de preços rastreados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM price_history')
        result = cursor.fetchone()
        conn.close()
        return result['count']

    def count_active_alerts(self) -> int:
        """Contar alertas ativos"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM monitors WHERE active = 1')
        result = cursor.fetchone()
        conn.close()
        return result['count']

    def get_popular_routes(self, limit: int = 10) -> List[Dict]:
        """Obter rotas mais populares"""
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT r.origin, r.destination, COUNT(p.id) as search_count,
                   MIN(p.price) as min_price, AVG(p.price) as avg_price
            FROM routes r
            JOIN price_history p ON r.id = p.route_id
            GROUP BY r.origin, r.destination
            ORDER BY search_count DESC
            LIMIT ?
        ''', (limit,))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]
