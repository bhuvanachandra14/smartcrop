import { useState } from 'react'
import './App.css'
import Dashboard from './components/Dashboard'
import Scanner from './components/Scanner'

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');

  return (
    <div className="app-container">
      <header className="header glass">
        <div className="logo">🌱 <span>AgriSmart</span></div>
        <div className="profile">👤</div>
      </header>

      <main className="main-content">
        {activeTab === 'dashboard' && <Dashboard />}
        {activeTab === 'scanner' && <Scanner />}
      </main>

      <nav className="nav-bar glass">
        <button 
          className={`nav-item ${activeTab === 'dashboard' ? 'active' : ''}`}
          onClick={() => setActiveTab('dashboard')}
        >
          <span className="icon">📊</span>
          <span>Home</span>
        </button>
        <button 
          className={`nav-item ${activeTab === 'scanner' ? 'active' : ''}`}
          onClick={() => setActiveTab('scanner')}
        >
          <span className="icon">📷</span>
          <span>Scanner</span>
        </button>
      </nav>
    </div>
  )
}

export default App
