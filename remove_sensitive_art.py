#!/usr/bin/env python3
"""Remove sensitive artworks from the gallery"""

import os
import sys
import mysql.connector

# Add parent directory to path so we can import config
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(script_dir, 'vermillion_gallery'))

from config.settings import Config

conn = mysql.connector.connect(
    host=Config.MYSQL_HOST,
    user=Config.MYSQL_USER,
    password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DB
)

cur = conn.cursor()

# Remove sensitive artworks depicting nudity
sensitive_artworks = ['My Birth']

for title in sensitive_artworks:
    cur.execute("DELETE FROM artworks WHERE title = %s", (title,))
    deleted = cur.rowcount
    print(f"Deleted '{title}': {deleted} artwork(s)")

conn.commit()
cur.close()
conn.close()

print("\nDone! Sensitive artworks removed.")
