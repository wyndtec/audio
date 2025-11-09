import React, { useState } from 'react'
import './SearchForm.css'

function SearchForm({ onSearch, loading }) {
  const [formData, setFormData] = useState({
    origin: 'GRU',
    destination: 'RIO',
    departure_date: '',
    return_date: '',
    passengers: 1
  })

  const airports = [
    { code: 'GRU', name: 'São Paulo (Guarulhos)' },
    { code: 'CGH', name: 'São Paulo (Congonhas)' },
    { code: 'GIG', name: 'Rio de Janeiro (Galeão)' },
    { code: 'SDU', name: 'Rio de Janeiro (Santos Dumont)' },
    { code: 'BSB', name: 'Brasília' },
    { code: 'CNF', name: 'Belo Horizonte' },
    { code: 'SSA', name: 'Salvador' },
    { code: 'FOR', name: 'Fortaleza' },
    { code: 'REC', name: 'Recife' },
    { code: 'CWB', name: 'Curitiba' },
    { code: 'POA', name: 'Porto Alegre' },
    { code: 'MAO', name: 'Manaus' }
  ]

  const handleSubmit = (e) => {
    e.preventDefault()
    if (!formData.departure_date) {
      alert('Por favor, selecione a data de partida')
      return
    }
    onSearch(formData)
  }

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  return (
    <div className="search-form-container card fade-in">
      <h2 className="form-title">Buscar Passagens</h2>
      <form onSubmit={handleSubmit} className="search-form">
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="origin">Origem</label>
            <select
              id="origin"
              name="origin"
              value={formData.origin}
              onChange={handleChange}
              className="form-control"
            >
              {airports.map(airport => (
                <option key={airport.code} value={airport.code}>
                  {airport.name}
                </option>
              ))}
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="destination">Destino</label>
            <select
              id="destination"
              name="destination"
              value={formData.destination}
              onChange={handleChange}
              className="form-control"
            >
              {airports.map(airport => (
                <option key={airport.code} value={airport.code}>
                  {airport.name}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="departure_date">Data de Ida</label>
            <input
              type="date"
              id="departure_date"
              name="departure_date"
              value={formData.departure_date}
              onChange={handleChange}
              className="form-control"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="return_date">Data de Volta (Opcional)</label>
            <input
              type="date"
              id="return_date"
              name="return_date"
              value={formData.return_date}
              onChange={handleChange}
              className="form-control"
            />
          </div>

          <div className="form-group">
            <label htmlFor="passengers">Passageiros</label>
            <input
              type="number"
              id="passengers"
              name="passengers"
              value={formData.passengers}
              onChange={handleChange}
              min="1"
              max="9"
              className="form-control"
            />
          </div>
        </div>

        <button type="submit" className="btn btn-primary btn-large" disabled={loading}>
          {loading ? (
            <>
              <span className="loading"></span>
              Buscando...
            </>
          ) : (
            <>
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                <circle cx="11" cy="11" r="8"/>
                <path d="m21 21-4.35-4.35"/>
              </svg>
              Buscar Voos
            </>
          )}
        </button>
      </form>
    </div>
  )
}

export default SearchForm
