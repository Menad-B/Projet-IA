import React from 'react'
import { Link } from 'react-router-dom'

function Header() {
  return (
    <header className="bg-black/30 backdrop-blur-md border-b border-white/10">
      <nav className="container mx-auto px-4 py-4 flex items-center justify-between">
        <Link to="/" className="text-2xl font-bold text-white flex items-center gap-2">
          🏆 <span className="bg-gradient-to-r from-yellow-400 to-highlight bg-clip-text text-transparent">
            WC 2026 IA
          </span>
        </Link>
        <ul className="flex gap-6">
          <li><Link to="/" className="hover:text-highlight transition-colors">Accueil</Link></li>
          <li><Link to="/teams" className="hover:text-highlight transition-colors">Équipes</Link></li>
          <li><Link to="/predictions" className="hover:text-highlight transition-colors">Pronostics</Link></li>
          <li><Link to="/about" className="hover:text-highlight transition-colors">À propos</Link></li>
        </ul>
      </nav>
    </header>
  )
}

export default Header
