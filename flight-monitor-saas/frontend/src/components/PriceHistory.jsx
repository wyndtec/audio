import React, { useEffect, useState } from 'react'
import './PriceHistory.css'
import { API_URL } from '../config'

function PriceHistory({ routeId }) {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchHistory = async () => {
      try {
        const response = await fetch(`${API_URL}/routes/${routeId}/history?days=30`)
        const data = await response.json()
        setHistory(data.history)
      } catch (error) {
        console.error('Erro ao buscar histórico:', error)
      } finally {
        setLoading(false)
      }
    }

    if (routeId) {
      fetchHistory()
    }
  }, [routeId])

  const formatPrice = (price) => {
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    }).format(price)
  }

  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('pt-BR', {
      day: '2-digit',
      month: 'short',
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  if (loading) {
    return (
      <div className="price-history card">
        <h3>Histórico de Preços</h3>
        <div className="loading-state">
          <div className="loading"></div>
          <p>Carregando histórico...</p>
        </div>
      </div>
    )
  }

  if (history.length === 0) {
    return (
      <div className="price-history card">
        <h3>Histórico de Preços</h3>
        <p className="empty-state">Nenhum histórico disponível ainda. Continue buscando para acumular dados!</p>
      </div>
    )
  }

  const minPrice = Math.min(...history.map(h => h.price))
  const maxPrice = Math.max(...history.map(h => h.price))

  return (
    <div className="price-history card fade-in">
      <h3>Histórico de Preços (Últimos 30 dias)</h3>

      <div className="history-chart">
        <div className="chart-bars">
          {history.slice(0, 20).reverse().map((item, index) => {
            const percentage = ((item.price - minPrice) / (maxPrice - minPrice)) * 100
            const isLowest = item.price === minPrice
            const isHighest = item.price === maxPrice

            return (
              <div key={index} className="bar-container">
                <div
                  className={`price-bar ${isLowest ? 'lowest' : ''} ${isHighest ? 'highest' : ''}`}
                  style={{ height: `${percentage}%` }}
                  title={`${formatPrice(item.price)} - ${formatDate(item.checked_at)}`}
                >
                  <span className="bar-tooltip">
                    {formatPrice(item.price)}
                    <br />
                    <small>{item.airline}</small>
                  </span>
                </div>
              </div>
            )
          })}
        </div>

        <div className="chart-legend">
          <div className="legend-item">
            <span className="legend-color lowest"></span>
            <span>Menor Preço: {formatPrice(minPrice)}</span>
          </div>
          <div className="legend-item">
            <span className="legend-color highest"></span>
            <span>Maior Preço: {formatPrice(maxPrice)}</span>
          </div>
        </div>
      </div>

      <div className="history-table">
        <h4>Últimas Atualizações</h4>
        <div className="table-responsive">
          <table>
            <thead>
              <tr>
                <th>Data/Hora</th>
                <th>Companhia</th>
                <th>Preço</th>
              </tr>
            </thead>
            <tbody>
              {history.slice(0, 10).map((item, index) => (
                <tr key={index}>
                  <td>{formatDate(item.checked_at)}</td>
                  <td>{item.airline}</td>
                  <td className="price-cell">{formatPrice(item.price)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

export default PriceHistory
