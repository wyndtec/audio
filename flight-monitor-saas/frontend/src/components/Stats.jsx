import React, { useEffect, useState } from 'react'
import './Stats.css'
import { API_URL } from '../config'

function Stats() {
  const [stats, setStats] = useState(null)

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await fetch(`${API_URL}/stats/global`)
        const data = await response.json()
        setStats(data)
      } catch (error) {
        console.error('Erro ao buscar estatísticas:', error)
      }
    }

    fetchStats()
  }, [])

  if (!stats) {
    return null
  }

  return (
    <div className="stats-section fade-in">
      <h2 className="section-title">Estatísticas da Plataforma</h2>

      <div className="stats-grid">
        <div className="stat-card card">
          <div className="stat-icon routes">
            <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="12" cy="12" r="10"/>
              <line x1="2" y1="12" x2="22" y2="12"/>
              <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
            </svg>
          </div>
          <div className="stat-content">
            <h3 className="stat-number">{stats.total_routes.toLocaleString()}</h3>
            <p className="stat-label">Rotas Monitoradas</p>
          </div>
        </div>

        <div className="stat-card card">
          <div className="stat-icon monitors">
            <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/>
              <path d="M13.73 21a2 2 0 0 1-3.46 0"/>
            </svg>
          </div>
          <div className="stat-content">
            <h3 className="stat-number">{stats.total_monitors.toLocaleString()}</h3>
            <p className="stat-label">Alertas Ativos</p>
          </div>
        </div>

        <div className="stat-card card">
          <div className="stat-icon prices">
            <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <line x1="12" y1="1" x2="12" y2="23"/>
              <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>
            </svg>
          </div>
          <div className="stat-content">
            <h3 className="stat-number">{stats.total_prices_tracked.toLocaleString()}</h3>
            <p className="stat-label">Preços Rastreados</p>
          </div>
        </div>

        <div className="stat-card card">
          <div className="stat-icon alerts">
            <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>
            </svg>
          </div>
          <div className="stat-content">
            <h3 className="stat-number">{stats.active_alerts.toLocaleString()}</h3>
            <p className="stat-label">Usuários Ativos</p>
          </div>
        </div>
      </div>

      <div className="features-section">
        <h3>Por que usar o Flight Monitor?</h3>

        <div className="features-grid">
          <div className="feature-card card">
            <div className="feature-icon">📊</div>
            <h4>Análise Inteligente</h4>
            <p>Algoritmos avançados analisam padrões de preços e identificam o melhor momento para comprar</p>
          </div>

          <div className="feature-card card">
            <div className="feature-icon">🎯</div>
            <h4>Recomendações Precisas</h4>
            <p>Recomendações personalizadas baseadas em histórico de preços e tendências de mercado</p>
          </div>

          <div className="feature-card card">
            <div className="feature-icon">⚡</div>
            <h4>Alertas em Tempo Real</h4>
            <p>Receba notificações quando os preços caírem para seu limite desejado</p>
          </div>

          <div className="feature-card card">
            <div className="feature-icon">💰</div>
            <h4>Economia Garantida</h4>
            <p>Economize até 40% comprando no momento ideal identificado pela plataforma</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Stats
