#!/usr/bin/env python3
import os
import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime

def setup_database():
    db_path = os.path.join(os.path.dirname(__file__), 'src', 'database', 'app.db')
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    # Remove existing database to start fresh
    if os.path.exists(db_path):
        os.remove(db_path)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create basic tables
    cursor.execute('''
        CREATE TABLE orgs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            billing_info TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            org_id INTEGER NOT NULL,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(120) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            role VARCHAR(20) DEFAULT 'owner',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1,
            FOREIGN KEY (org_id) REFERENCES orgs (id)
        )
    ''')
    
    # Create demo organization
    cursor.execute('''
        INSERT INTO orgs (name, created_at, is_active)
        VALUES (?, ?, ?)
    ''', ("Demo Organization", datetime.utcnow().isoformat(), 1))
    
    org_id = cursor.lastrowid
    
    # Create demo user
    password_hash = generate_password_hash("demo123")
    cursor.execute('''
        INSERT INTO users (org_id, name, email, password_hash, role, created_at, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (org_id, "Demo User", "demo@example.com", password_hash, "owner", datetime.utcnow().isoformat(), 1))
    
    conn.commit()
    conn.close()
    
    print("✅ Database initialized successfully!")
    print("📧 Login: demo@example.com")
    print("🔑 Password: demo123")

if __name__ == "__main__":
    setup_database()
