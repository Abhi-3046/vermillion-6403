-- ============================================================
-- Vermillion Gallery — MySQL Schema
-- Run this FIRST before seed.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS vermillion_gallery CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE vermillion_gallery;

-- Artists & Poets (unified table)
CREATE TABLE IF NOT EXISTS artists (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    type ENUM('painter', 'poet', 'both') DEFAULT 'painter',
    nationality VARCHAR(100),
    birth_year INT,
    death_year INT,
    bio TEXT,
    famous_quote TEXT,
    photo_url VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Artworks / Paintings
CREATE TABLE IF NOT EXISTS artworks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(300) NOT NULL,
    artist_id INT NOT NULL,
    image_url LONGTEXT,
    thumbnail_url LONGTEXT,
    year VARCHAR(20),
    medium VARCHAR(200),
    location VARCHAR(200),
    meaning TEXT,
    mood_tags VARCHAR(300),
    era ENUM('Classical', 'Modern', 'Contemporary') DEFAULT 'Modern',
    is_wander TINYINT(1) DEFAULT 1,
    total_views INT DEFAULT 0,
    total_likes INT DEFAULT 0,
    wander_views INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (artist_id) REFERENCES artists(id) ON DELETE CASCADE
);

-- Poems
CREATE TABLE IF NOT EXISTS poems (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(300) NOT NULL,
    poet_id INT NOT NULL,
    teaser TEXT,
    full_text TEXT NOT NULL,
    meaning TEXT,
    mood_tags VARCHAR(300),
    genre VARCHAR(100) DEFAULT 'Free Verse',
    is_wander TINYINT(1) DEFAULT 1,
    total_views INT DEFAULT 0,
    total_likes INT DEFAULT 0,
    wander_views INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (poet_id) REFERENCES artists(id) ON DELETE CASCADE
);

-- All view events across all sections
CREATE TABLE IF NOT EXISTS content_views (
    id INT AUTO_INCREMENT PRIMARY KEY,
    content_type ENUM('artwork', 'poem') NOT NULL,
    content_id INT NOT NULL,
    source ENUM('gallery', 'poetry', 'wander') NOT NULL,
    session_id VARCHAR(100),
    ip_hash VARCHAR(64),
    viewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_content (content_type, content_id),
    INDEX idx_source (source)
);

-- Like / Unlike events (one per session per piece)
CREATE TABLE IF NOT EXISTS content_likes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    content_type ENUM('artwork', 'poem') NOT NULL,
    content_id INT NOT NULL,
    session_id VARCHAR(100) NOT NULL,
    liked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_like (content_type, content_id, session_id)
);

-- Wander-specific session tracking
CREATE TABLE IF NOT EXISTS wander_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    content_type ENUM('artwork', 'poem') NOT NULL,
    content_id INT NOT NULL,
    action ENUM('stayed', 'walked_past') NOT NULL,
    seconds_spent INT DEFAULT 0,
    session_id VARCHAR(100),
    viewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_wander_content (content_type, content_id)
);
