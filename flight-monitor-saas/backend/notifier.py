import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, List
import os
from datetime import datetime
from database import Database

class Notifier:
    """Sistema de notificações por email"""

    def __init__(self, database: Database):
        self.db = database
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")

    def send_price_alert(self, monitor_id: int, price_data: Dict):
        """Enviar alerta de preço por email"""
        monitor = self.db.get_monitor(monitor_id)

        if not monitor:
            return {"error": "Monitor não encontrado"}

        # Verificar se SMTP está configurado
        if not self.smtp_user or not self.smtp_password:
            print(f"⚠️  SMTP não configurado. Alerta simulado para {monitor['email']}")
            return self._log_alert(monitor_id, price_data, simulated=True)

        try:
            # Criar mensagem
            message = self._create_email_message(monitor, price_data)

            # Enviar email
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.send_message(message)

            # Registrar alerta enviado
            return self._log_alert(monitor_id, price_data)

        except Exception as e:
            print(f"Erro ao enviar email: {e}")
            return {"error": str(e)}

    def _create_email_message(self, monitor: Dict, price_data: Dict) -> MIMEMultipart:
        """Criar mensagem de email formatada"""
        message = MIMEMultipart("alternative")
        message["Subject"] = f"✈️ Alerta de Preço: {monitor['origin']} → {monitor['destination']}"
        message["From"] = self.smtp_user
        message["To"] = monitor['email']

        # Formatar preço
        price = price_data.get('current_price', 0)
        price_formatted = f"R$ {price:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

        # Texto simples
        text = f"""
        Alerta de Preço - Flight Monitor

        Rota: {monitor['origin']} → {monitor['destination']}
        Data de partida: {monitor['departure_date']}

        Preço atual: {price_formatted}

        {price_data.get('message', 'Preço interessante detectado!')}

        Acesse a plataforma para ver mais detalhes e comprar.

        ---
        Flight Monitor SaaS
        """

        # HTML
        html = f"""
        <html>
          <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
            <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
              <h1 style="color: #667eea;">✈️ Alerta de Preço</h1>

              <div style="background: #f9fafb; padding: 20px; border-radius: 8px; margin: 20px 0;">
                <h2 style="margin-top: 0;">
                  {monitor['origin']} → {monitor['destination']}
                </h2>
                <p><strong>Data de partida:</strong> {monitor['departure_date']}</p>
              </div>

              <div style="background: #667eea; color: white; padding: 30px; border-radius: 8px; text-align: center; margin: 20px 0;">
                <p style="margin: 0; font-size: 14px;">Preço Atual</p>
                <h1 style="margin: 10px 0; font-size: 36px;">{price_formatted}</h1>
              </div>

              <p style="font-size: 16px; background: #d1fae5; padding: 15px; border-radius: 8px; border-left: 4px solid #10b981;">
                <strong>{price_data.get('message', 'Preço interessante detectado!')}</strong>
              </p>

              <div style="text-align: center; margin: 30px 0;">
                <a href="http://localhost:3000" style="background: #667eea; color: white; padding: 15px 30px; text-decoration: none; border-radius: 8px; display: inline-block;">
                  Ver Detalhes e Comprar
                </a>
              </div>

              <hr style="border: none; border-top: 1px solid #e5e7eb; margin: 30px 0;">

              <p style="font-size: 12px; color: #6b7280; text-align: center;">
                Flight Monitor SaaS - Monitoramento Inteligente de Passagens Aéreas<br>
                © 2024 Todos os direitos reservados
              </p>
            </div>
          </body>
        </html>
        """

        part1 = MIMEText(text, "plain")
        part2 = MIMEText(html, "html")

        message.attach(part1)
        message.attach(part2)

        return message

    def _log_alert(self, monitor_id: int, price_data: Dict, simulated: bool = False) -> Dict:
        """Registrar alerta no banco de dados"""
        conn = self.db.get_connection()
        cursor = conn.cursor()

        message = price_data.get('message', 'Alerta de preço')
        if simulated:
            message = f"[SIMULADO] {message}"

        cursor.execute('''
            INSERT INTO alerts (monitor_id, price, message)
            VALUES (?, ?, ?)
        ''', (monitor_id, price_data.get('current_price', 0), message))

        alert_id = cursor.lastrowid
        conn.commit()
        conn.close()

        return {
            "alert_id": alert_id,
            "sent_at": datetime.now().isoformat(),
            "simulated": simulated
        }

    def get_alerts_for_monitor(self, monitor_id: int) -> List[Dict]:
        """Obter todos os alertas de um monitor"""
        conn = self.db.get_connection()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT * FROM alerts
            WHERE monitor_id = ?
            ORDER BY sent_at DESC
        ''', (monitor_id,))

        rows = cursor.fetchall()
        conn.close()

        return [dict(row) for row in rows]

    def check_and_send_alerts(self):
        """Verificar todos os monitores ativos e enviar alertas se necessário"""
        conn = self.db.get_connection()
        cursor = conn.cursor()

        # Buscar monitores ativos
        cursor.execute('SELECT * FROM monitors WHERE active = 1')
        monitors = cursor.fetchall()
        conn.close()

        alerts_sent = 0

        for monitor in monitors:
            # Obter preço atual da rota
            history = self.db.get_price_history(monitor['route_id'], days=1)

            if not history:
                continue

            current_price = history[0]['price']

            # Verificar se deve enviar alerta
            should_alert = False
            message = ""

            if monitor['price_threshold'] and current_price <= monitor['price_threshold']:
                should_alert = True
                message = f"O preço caiu para R$ {current_price:.2f}, abaixo do seu limite de R$ {monitor['price_threshold']:.2f}!"

            if should_alert:
                self.send_price_alert(monitor['id'], {
                    'current_price': current_price,
                    'message': message
                })
                alerts_sent += 1

        return {
            "monitors_checked": len(monitors),
            "alerts_sent": alerts_sent
        }
