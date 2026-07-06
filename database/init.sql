-- ============================================
-- Schéma de base de données - Pronostics IA WC 2026
-- ============================================

-- Table des équipes
CREATE TABLE IF NOT EXISTS teams (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    country_code VARCHAR(3) NOT NULL,
    fifa_ranking INTEGER,
    confederation VARCHAR(20),
    group_stage VARCHAR(5),
    flag_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Statistiques des équipes
CREATE TABLE IF NOT EXISTS team_stats (
    id SERIAL PRIMARY KEY,
    team_id INTEGER REFERENCES teams(id) ON DELETE CASCADE,
    matches_played INTEGER DEFAULT 0,
    wins INTEGER DEFAULT 0,
    draws INTEGER DEFAULT 0,
    losses INTEGER DEFAULT 0,
    goals_for INTEGER DEFAULT 0,
    goals_against INTEGER DEFAULT 0,
    clean_sheets INTEGER DEFAULT 0,
    form_last_5 VARCHAR(5) DEFAULT '',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Historique des matchs
CREATE TABLE IF NOT EXISTS matches (
    id SERIAL PRIMARY KEY,
    home_team_id INTEGER REFERENCES teams(id),
    away_team_id INTEGER REFERENCES teams(id),
    home_score INTEGER,
    away_score INTEGER,
    match_date DATE NOT NULL,
    competition VARCHAR(100),
    stage VARCHAR(50),
    venue VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Prédictions IA
CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    home_team_id INTEGER REFERENCES teams(id),
    away_team_id INTEGER REFERENCES teams(id),
    predicted_winner INTEGER REFERENCES teams(id),
    home_win_prob DECIMAL(5,4),
    draw_prob DECIMAL(5,4),
    away_win_prob DECIMAL(5,4),
    confidence DECIMAL(5,4),
    model_version VARCHAR(50),
    stage VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index pour les performances
CREATE INDEX IF NOT EXISTS idx_matches_date ON matches(match_date);
CREATE INDEX IF NOT EXISTS idx_matches_teams ON matches(home_team_id, away_team_id);
CREATE INDEX IF NOT EXISTS idx_predictions_teams ON predictions(home_team_id, away_team_id);
CREATE INDEX IF NOT EXISTS idx_team_stats_team ON team_stats(team_id);

-- ============================================
-- Données initiales - Équipes qualifiées WC 2026
-- ============================================

INSERT INTO teams (name, country_code, fifa_ranking, confederation) VALUES
    ('Argentina', 'ARG', 1, 'CONMEBOL'),
    ('France', 'FRA', 2, 'UEFA'),
    ('Belgium', 'BEL', 3, 'UEFA'),
    ('England', 'ENG', 4, 'UEFA'),
    ('Brazil', 'BRA', 5, 'CONMEBOL'),
    ('Netherlands', 'NED', 6, 'UEFA'),
    ('Portugal', 'POR', 7, 'UEFA'),
    ('Spain', 'ESP', 8, 'UEFA'),
    ('Italy', 'ITA', 9, 'UEFA'),
    ('Croatia', 'CRO', 10, 'UEFA'),
    ('United States', 'USA', 11, 'CONCACAF'),
    ('Mexico', 'MEX', 12, 'CONCACAF'),
    ('Germany', 'GER', 13, 'UEFA'),
    ('Uruguay', 'URU', 14, 'CONMEBOL'),
    ('Colombia', 'COL', 15, 'CONMEBOL'),
    ('Japan', 'JPN', 16, 'AFC'),
    ('Morocco', 'MAR', 17, 'CAF'),
    ('Senegal', 'SEN', 18, 'CAF'),
    ('South Korea', 'KOR', 19, 'AFC'),
    ('Australia', 'AUS', 20, 'AFC'),
    ('Canada', 'CAN', 21, 'CONCACAF'),
    ('Switzerland', 'SUI', 22, 'UEFA'),
    ('Denmark', 'DEN', 23, 'UEFA'),
    ('Serbia', 'SRB', 24, 'UEFA')
ON CONFLICT (name) DO NOTHING;
