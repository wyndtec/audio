import React from 'react'
import './FlightResults.css'

function FlightResults({ flights }) {
  const formatPrice = (price) => {
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    }).format(price)
  }

  return (
    <div className="flight-results fade-in">
      <h2 className="section-title">Voos Encontrados ({flights.length})</h2>

      <div className="flights-grid">
        {flights.map((flight, index) => (
          <div key={index} className="flight-card card">
            <div className="flight-header">
              <div className="airline-info">
                <div className="airline-logo">{flight.airline.charAt(0)}</div>
                <div>
                  <h3 className="airline-name">{flight.airline}</h3>
                  <p className="flight-number">{flight.flight_number}</p>
                </div>
              </div>
              <div className="price-tag">
                {index === 0 && <span className="best-price-badge">Melhor Preço</span>}
                <div className="price">{formatPrice(flight.price)}</div>
              </div>
            </div>

            <div className="flight-details">
              <div className="flight-time">
                <div className="time-info">
                  <span className="time">{flight.departure_time}</span>
                  <span className="label">Partida</span>
                </div>
                <div className="flight-duration">
                  <div className="duration-line">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                      <path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>
                    </svg>
                  </div>
                  <span className="duration">{flight.duration}</span>
                  {flight.stops === 0 ? (
                    <span className="stops-badge direct">Direto</span>
                  ) : (
                    <span className="stops-badge">{flight.stops} parada{flight.stops > 1 ? 's' : ''}</span>
                  )}
                </div>
                <div className="time-info">
                  <span className="time">{flight.arrival_time}</span>
                  <span className="label">Chegada</span>
                </div>
              </div>

              <div className="flight-footer">
                <span className="seats-available">
                  {flight.available_seats} assentos disponíveis
                </span>
                <button className="btn btn-primary btn-select">
                  Selecionar
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default FlightResults
