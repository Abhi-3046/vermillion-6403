"""
Simple DB verification script: prints counts and sample rows.
"""
import os
import sys
import mysql.connector

# ensure path for config
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from config.settings import Config

def verify():
    conn = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DB
    )
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT COUNT(*) as cnt FROM artists")
    artists = cur.fetchone()['cnt']
    cur.execute("SELECT COUNT(*) as cnt FROM artworks")
    artworks = cur.fetchone()['cnt']
    cur.execute("SELECT COUNT(*) as cnt FROM poems")
    poems = cur.fetchone()['cnt']
    print(f"Artists: {artists}\nArtworks: {artworks}\nPoems: {poems}\n")
    print("Sample artwork:")
    cur.execute("SELECT id, title, mood_tags FROM artworks LIMIT 5")
    for r in cur.fetchall():
        print(r)
    print("\nSample poem:")
    cur.execute("SELECT id, title, mood_tags FROM poems LIMIT 5")
    for r in cur.fetchall():
        print(r)
    cur.close()
    conn.close()

if __name__ == '__main__':
    verify()
