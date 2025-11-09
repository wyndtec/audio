import React from 'react'
import './PriceAnalysis.css'

function PriceAnalysis({ analysis }) {
  const formatPrice = (price) => {
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    }).format(price)
  }

  const getRecommendationColor = (recommendation) => {
    switch (recommendation) {
      case 'buy_now':
        return '#10b981'
      case 'consider_buying':
        return '#3b82f6'
      case 'monitor':
        return '#f59e0b'
      case 'wait':
        return '#ef4444'
      default:
        return '#6b7280'
    }
  }

  const getRecommendationIcon = (recommendation) => {
    switch (recommendation) {
      case 'buy_now':
        return '✓'
      case 'consider_buying':
        return '↗'
      case 'monitor':
        return '○'
      case 'wait':
        return '✕'
      default:
        return '?'
    }
  }

  const getPriceLevelBadge = (level) => {
    switch (level) {
      case 'low':
        return <span className="badge badge-success">Preço Baixo</span>
      case 'medium':
        return <span className="badge badge-info">Preço Médio</span>
      case 'high':
        return <span className="badge badge-danger">Preço Alto</span>
      default:
        return <span className="badge">Analisando...</span>
    }
  }

  const getTrendIcon = (trend) => {
    switch (trend) {
      case 'increasing':
        return <span className="trend-icon up">↗ Em Alta</span>
      case 'decreasing':
        return <span className="trend-icon down">↘ Em Queda</span>
      case 'stable':
        return <span className="trend-icon stable">→ Estável</span>
      default:
        return <span className="trend-icon">— Indefinido</span>
    }
  }

  return (
    <div className="price-analysis fade-in">
      <h2 className="section-title">Análise Inteligente de Preços</h2>

      <div className="analysis-grid">
        <div className="recommendation-card card" style={{ borderLeft: `4px solid ${getRecommendationColor(analysis.recommendation)}` }}>
          <div className="recommendation-header">
            <span className="recommendation-icon" style={{ background: getRecommendationColor(analysis.recommendation) }}>
              {getRecommendationIcon(analysis.recommendation)}
            </span>
            <div>
              <h3>Recomendação</h3>
              <p className="recommendation-message">{analysis.message}</p>
            </div>
          </div>

          <div className="confidence-bar">
            <div className="confidence-label">
              <span>Confiança</span>
              <span className="confidence-value">{Math.round(analysis.confidence * 100)}%</span>
            </div>
            <div className="progress-bar">
              <div
                className="progress-fill"
                style={{
                  width: `${analysis.confidence * 100}%`,
                  background: getRecommendationColor(analysis.recommendation)
                }}
              />
            </div>
          </div>

          {analysis.should_buy && (
            <button className="btn btn-primary btn-buy-action">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <path d="M9 11l3 3L22 4"/>
                <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>
              </svg>
              Comprar Agora
            </button>
          )}
        </div>

        <div className="price-stats card">
          <h3>Estatísticas de Preço</h3>

          <div className="stats-grid">
            <div className="stat-item">
              <span className="stat-label">Preço Atual</span>
              <span className="stat-value primary">{formatPrice(analysis.current_price)}</span>
            </div>

            <div className="stat-item">
              <span className="stat-label">Preço Médio</span>
              <span className="stat-value">{formatPrice(analysis.avg_price)}</span>
            </div>

            <div className="stat-item">
              <span className="stat-label">Menor Preço</span>
              <span className="stat-value success">{formatPrice(analysis.min_price)}</span>
            </div>

            <div className="stat-item">
              <span className="stat-label">Economia vs Média</span>
              <span className={`stat-value ${analysis.savings_vs_avg > 0 ? 'success' : 'danger'}`}>
                {analysis.savings_vs_avg > 0 ? '+' : ''}{formatPrice(Math.abs(analysis.savings_vs_avg))}
              </span>
            </div>
          </div>

          <div className="price-indicators">
            <div className="indicator">
              <span className="indicator-label">Nível de Preço</span>
              {getPriceLevelBadge(analysis.price_level)}
            </div>

            <div className="indicator">
              <span className="indicator-label">Tendência</span>
              {getTrendIcon(analysis.trend)}
            </div>

            <div className="indicator">
              <span className="indicator-label">Volatilidade</span>
              <span className="volatility-value">{analysis.volatility.toFixed(2)}%</span>
            </div>
          </div>
        </div>

        <div className="insights-card card">
          <h3>Insights da Análise</h3>
          <ul className="insights-list">
            {analysis.reasons.map((reason, index) => (
              <li key={index} className="insight-item">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <circle cx="12" cy="12" r="10"/>
                  <path d="M12 16v-4"/>
                  <path d="M12 8h.01"/>
                </svg>
                {reason}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  )
}

export default PriceAnalysis
