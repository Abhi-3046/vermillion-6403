#!/usr/bin/env python3
"""Reset database and repopulate with new image URLs"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'vermillion_gallery'))

from vermillion_gallery.database.populate_gallery import populate_database
import mysql.connector
from vermillion_gallery.config.settings import Config

# Clear existing data
print("Clearing existing artworks and poems...")
conn = mysql.connector.connect(
    host=Config.MYSQL_HOST,
    user=Config.MYSQL_USER,
    password=Config.MYSQL_PASSWORD,
    database=Config.MYSQL_DB
)
cur = conn.cursor()
cur.execute("DELETE FROM poems")
cur.execute("DELETE FROM artworks")
cur.execute("DELETE FROM artists")
conn.commit()
print("✓ Database cleared")
cur.close()
conn.close()

# Re-populate
print("\nRepopulating database with new image URLs...")
populate_database()
print("\n✓ Done! Gallery updated with real images.")
