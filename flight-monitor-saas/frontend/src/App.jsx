import React, { useState } from 'react'
import './App.css'
import SearchForm from './components/SearchForm'
import FlightResults from './components/FlightResults'
import PriceAnalysis from './components/PriceAnalysis'
import PriceHistory from './components/PriceHistory'
import Header from './components/Header'
import Stats from './components/Stats'
import { API_URL } from './config'

function App() {
  const [currentRoute, setCurrentRoute] = useState(null)
  const [flights, setFlights] = useState([])
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleSearch = async (searchData) => {
    setLoading(true)
    try {
      const response = await fetch(`${API_URL}/routes/search`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(searchData),
      })

      const data = await response.json()
      setCurrentRoute(data.route_id)
      setFlights(data.flights)

      // Buscar análise após busca
      setTimeout(async () => {
        const analysisResponse = await fetch(`${API_URL}/routes/${data.route_id}/recommendation`)
        const analysisData = await analysisResponse.json()
        setAnalysis(analysisData)
      }, 1000)
    } catch (error) {
      console.error('Erro ao buscar voos:', error)
      alert('Erro ao buscar voos. Tente novamente.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="App">
      <Header />

      <main className="main-content">
        <div className="container">
          <section className="hero-section fade-in">
            <h1 className="hero-title">
              Encontre o Melhor Momento para Comprar suas Passagens
            </h1>
            <p className="hero-subtitle">
              Monitoramento inteligente de preços com análise preditiva e recomendações personalizadas
            </p>
          </section>

          <SearchForm onSearch={handleSearch} loading={loading} />

          {loading && (
            <div className="loading-container">
              <div className="loading-spinner"></div>
              <p>Buscando melhores preços...</p>
            </div>
          )}

          {flights.length > 0 && (
            <>
              <FlightResults flights={flights} />
              {analysis && <PriceAnalysis analysis={analysis} />}
              {currentRoute && <PriceHistory routeId={currentRoute} />}
            </>
          )}

          {!loading && flights.length === 0 && <Stats />}
        </div>
      </main>

      <footer className="footer">
        <div className="container">
          <p>Flight Monitor SaaS - Monitoramento Inteligente de Passagens Aéreas © 2024</p>
        </div>
      </footer>
    </div>
  )
}

export default App
