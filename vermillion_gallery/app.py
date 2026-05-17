import os
import uuid
import json
import hashlib
import jwt
import datetime
from functools import wraps
from flask import (Flask, render_template, request, jsonify, redirect,
                   url_for, session, make_response, flash)
from flask_mysqldb import MySQL
from config.settings import Config

app = Flask(__name__, 
            template_folder='app/templates',
            static_folder='app/static')
app.config.from_object(Config)
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)

# ─── Helpers ───────────────────────────────────────────────
def get_session_id():
    sid = request.cookies.get('vg_session')
    if not sid:
        sid = str(uuid.uuid4())
    return sid

def set_session_cookie(response, sid):
    response.set_cookie('vg_session', sid, max_age=60*60*24*365, httponly=True, samesite='Lax')
    return response

def get_ip_hash():
    ip = request.remote_addr or '0.0.0.0'
    return hashlib.sha256(ip.encode()).hexdigest()[:16]

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.cookies.get('admin_token')
        if not token:
            return redirect(url_for('admin_login'))
        try:
            jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ─── Public Routes ─────────────────────────────────────────
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT a.*, ar.name as artist_name FROM artworks a JOIN artists ar ON a.artist_id = ar.id ORDER BY a.total_likes DESC LIMIT 6")
    featured_art = cur.fetchall()
    cur.execute("SELECT p.*, ar.name as poet_name FROM poems p JOIN artists ar ON p.poet_id = ar.id ORDER BY p.total_likes DESC LIMIT 4")
    featured_poems = cur.fetchall()
    cur.close()
    return render_template('index.html', artworks=featured_art, poems=featured_poems)

@app.route('/api/health')
def health_check():
    """Check database connectivity and retrieve basic statistics"""
    try:
        cur = mysql.connection.cursor()
        
        # Check if we can connect and query
        cur.execute("SELECT COUNT(*) as artwork_count FROM artworks")
        artwork_result = cur.fetchone()
        artwork_count = artwork_result['artwork_count'] if artwork_result else 0
        
        cur.execute("SELECT COUNT(*) as artist_count FROM artists")
        artist_result = cur.fetchone()
        artist_count = artist_result['artist_count'] if artist_result else 0
        
        cur.execute("SELECT COUNT(*) as poem_count FROM poems")
        poem_result = cur.fetchone()
        poem_count = poem_result['poem_count'] if poem_result else 0
        
        cur.close()
        
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'artworks': artwork_count,
            'artists': artist_count,
            'poems': poem_count
        })
    except Exception as e:
        print(f"[HEALTH] Database error: {str(e)}")
        return jsonify({
            'status': 'unhealthy',
            'database': 'disconnected',
            'error': str(e)
        }), 500

@app.route('/gallery')
def gallery():
    try:
        cur = mysql.connection.cursor()
        mood = request.args.get('mood', '')
        artist = request.args.get('artist', '')
        era = request.args.get('era', '')
        search = request.args.get('search', '')

        query = "SELECT a.*, ar.name as artist_name FROM artworks a JOIN artists ar ON a.artist_id = ar.id WHERE 1=1"
        params = []
        if mood:
            query += " AND FIND_IN_SET(%s, a.mood_tags) > 0"
            params.append(mood)
        if artist:
            query += " AND a.artist_id = %s"
            params.append(artist)
        if era:
            query += " AND a.era = %s"
            params.append(era)
        if search:
            query += " AND (a.title LIKE %s OR ar.name LIKE %s)"
            params.extend([f'%{search}%', f'%{search}%'])
        query += " ORDER BY a.created_at DESC"

        print(f"[GALLERY] Executing query with params: {params}")
        cur.execute(query, params)
        artworks = cur.fetchall()
        print(f"[GALLERY] Retrieved {len(artworks)} artworks")
        
        if not artworks:
            print("[GALLERY] WARNING: No artworks returned from database!")
        
        cur.execute("SELECT DISTINCT id, name FROM artists WHERE type IN ('painter','both') ORDER BY name")
        artists = cur.fetchall()
        print(f"[GALLERY] Retrieved {len(artists)} artists")
        cur.close()
        moods = ['hope','grief','rage','wonder','love','protest','identity','resilience','melancholy','peace','pain','freedom','loss','war','joy']
        return render_template('gallery.html', artworks=artworks, artists=artists, moods=moods,
                               current_mood=mood, current_artist=artist, current_era=era, current_search=search)
    except Exception as e:
        print(f"[GALLERY] ERROR: {str(e)}")
        return f"Gallery Error: {str(e)}", 500

@app.route('/artwork/<int:id>')
def artwork_detail(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT a.*, ar.name as artist_name, ar.nationality, ar.photo_url as artist_photo, ar.id as artist_id_ref FROM artworks a JOIN artists ar ON a.artist_id = ar.id WHERE a.id = %s", (id,))
    artwork = cur.fetchone()
    if not artwork:
        return "Artwork not found", 404
    # Find paired poem by mood tag
    tags = artwork['mood_tags'].split(',') if artwork['mood_tags'] else []
    paired_poem = None
    if tags:
        cur.execute("SELECT p.*, ar.name as poet_name FROM poems p JOIN artists ar ON p.poet_id = ar.id WHERE FIND_IN_SET(%s, p.mood_tags) > 0 ORDER BY RAND() LIMIT 1", (tags[0].strip(),))
        paired_poem = cur.fetchone()
    sid = get_session_id()
    cur.execute("SELECT id FROM content_likes WHERE content_type='artwork' AND content_id=%s AND session_id=%s", (id, sid))
    is_liked = cur.fetchone() is not None
    cur.close()
    resp = make_response(render_template('artwork_detail.html', artwork=artwork, paired_poem=paired_poem, is_liked=is_liked))
    return set_session_cookie(resp, sid)

@app.route('/poetry')
def poetry():
    cur = mysql.connection.cursor()
    mood = request.args.get('mood', '')
    poet = request.args.get('poet', '')
    genre = request.args.get('genre', '')
    search = request.args.get('search', '')

    query = "SELECT p.*, ar.name as poet_name FROM poems p JOIN artists ar ON p.poet_id = ar.id WHERE 1=1"
    params = []
    if mood:
        query += " AND FIND_IN_SET(%s, p.mood_tags) > 0"
        params.append(mood)
    if poet:
        query += " AND p.poet_id = %s"
        params.append(poet)
    if genre:
        query += " AND p.genre = %s"
        params.append(genre)
    if search:
        query += " AND (p.title LIKE %s OR ar.name LIKE %s)"
        params.extend([f'%{search}%', f'%{search}%'])
    query += " ORDER BY p.created_at DESC"

    cur.execute(query, params)
    poems = cur.fetchall()
    cur.execute("SELECT DISTINCT id, name FROM artists WHERE type IN ('poet','both') ORDER BY name")
    poets = cur.fetchall()
    cur.close()
    moods = ['hope','grief','rage','wonder','love','protest','identity','resilience','melancholy','peace','pain','freedom','loss','war','joy']
    return render_template('poetry.html', poems=poems, poets=poets, moods=moods,
                           current_mood=mood, current_poet=poet, current_genre=genre, current_search=search)

@app.route('/poem/<int:id>')
def poem_detail(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT p.*, ar.name as poet_name, ar.nationality, ar.photo_url as poet_photo, ar.bio as poet_bio, ar.id as poet_id_ref FROM poems p JOIN artists ar ON p.poet_id = ar.id WHERE p.id = %s", (id,))
    poem = cur.fetchone()
    if not poem:
        return "Poem not found", 404
    tags = poem['mood_tags'].split(',') if poem['mood_tags'] else []
    paired_artwork = None
    if tags:
        cur.execute("SELECT a.*, ar.name as artist_name FROM artworks a JOIN artists ar ON a.artist_id = ar.id WHERE FIND_IN_SET(%s, a.mood_tags) > 0 ORDER BY RAND() LIMIT 1", (tags[0].strip(),))
        paired_artwork = cur.fetchone()
    sid = get_session_id()
    cur.execute("SELECT id FROM content_likes WHERE content_type='poem' AND content_id=%s AND session_id=%s", (id, sid))
    is_liked = cur.fetchone() is not None
    cur.close()
    resp = make_response(render_template('poem_detail.html', poem=poem, paired_artwork=paired_artwork, is_liked=is_liked))
    return set_session_cookie(resp, sid)

@app.route('/artist/<int:id>')
def artist_profile(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM artists WHERE id = %s", (id,))
    artist = cur.fetchone()
    if not artist:
        return "Artist not found", 404
    cur.execute("SELECT * FROM artworks WHERE artist_id = %s ORDER BY year", (id,))
    artworks = cur.fetchall()
    cur.execute("SELECT * FROM poems WHERE poet_id = %s ORDER BY title", (id,))
    poems = cur.fetchall()
    cur.close()
    return render_template('artist_profile.html', artist=artist, artworks=artworks, poems=poems)

@app.route('/wander')
def wander():
    return render_template('wander.html')

@app.route('/wander/next')
def wander_next():
    cur = mysql.connection.cursor()
    cur.execute("""
        (SELECT 'artwork' as type, id, title, image_url as media, mood_tags,
                (SELECT name FROM artists WHERE id = artworks.artist_id) as creator_name,
                meaning
         FROM artworks WHERE is_wander = 1)
        UNION ALL
        (SELECT 'poem' as type, id, title, full_text as media, mood_tags,
                (SELECT name FROM artists WHERE id = poems.poet_id) as creator_name,
                meaning
         FROM poems WHERE is_wander = 1)
        ORDER BY RAND() LIMIT 1
    """)
    piece = cur.fetchone()
    cur.close()
    if piece:
        return jsonify(dict(piece))
    return jsonify({'error': 'No content available'}), 404

@app.route('/about')
def about():
    return render_template('about.html')

# ─── AJAX Endpoints ───────────────────────────────────────
@app.route('/view', methods=['POST'])
def log_view():
    data = request.get_json()
    ct = data.get('content_type')
    cid = data.get('content_id')
    source = data.get('source', 'gallery')
    sid = get_session_id()
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO content_views (content_type, content_id, source, session_id, ip_hash) VALUES (%s,%s,%s,%s,%s)",
                (ct, cid, source, sid, get_ip_hash()))
    table = 'artworks' if ct == 'artwork' else 'poems'
    cur.execute(f"UPDATE {table} SET total_views = total_views + 1 WHERE id = %s", (cid,))
    if source == 'wander':
        cur.execute(f"UPDATE {table} SET wander_views = wander_views + 1 WHERE id = %s", (cid,))
    mysql.connection.commit()
    cur.close()
    resp = make_response(jsonify({'success': True}))
    return set_session_cookie(resp, sid)

@app.route('/like', methods=['POST'])
def toggle_like():
    data = request.get_json()
    ct = data.get('content_type')
    cid = data.get('content_id')
    sid = get_session_id()
    cur = mysql.connection.cursor()
    cur.execute("SELECT id FROM content_likes WHERE content_type=%s AND content_id=%s AND session_id=%s", (ct, cid, sid))
    existing = cur.fetchone()
    table = 'artworks' if ct == 'artwork' else 'poems'
    if existing:
        cur.execute("DELETE FROM content_likes WHERE id = %s", (existing['id'],))
        cur.execute(f"UPDATE {table} SET total_likes = GREATEST(total_likes - 1, 0) WHERE id = %s", (cid,))
        liked = False
    else:
        cur.execute("INSERT INTO content_likes (content_type, content_id, session_id) VALUES (%s,%s,%s)", (ct, cid, sid))
        cur.execute(f"UPDATE {table} SET total_likes = total_likes + 1 WHERE id = %s", (cid,))
        liked = True
    mysql.connection.commit()
    cur.execute(f"SELECT total_likes FROM {table} WHERE id = %s", (cid,))
    row = cur.fetchone()
    cur.close()
    resp = make_response(jsonify({'liked': liked, 'count': row['total_likes'] if row else 0}))
    return set_session_cookie(resp, sid)

@app.route('/wander/log', methods=['POST'])
def log_wander():
    data = request.get_json()
    sid = get_session_id()
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO wander_log (content_type, content_id, action, seconds_spent, session_id) VALUES (%s,%s,%s,%s,%s)",
                (data.get('content_type'), data.get('content_id'), data.get('action','walked_past'),
                 data.get('seconds_spent', 0), sid))
    mysql.connection.commit()
    cur.close()
    resp = make_response(jsonify({'success': True}))
    return set_session_cookie(resp, sid)

# ─── Admin Routes ──────────────────────────────────────────
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == app.config['ADMIN_USERNAME'] and password == app.config['ADMIN_PASSWORD']:
            token = jwt.encode({'user': username, 'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)},
                               app.config['SECRET_KEY'], algorithm='HS256')
            resp = make_response(redirect(url_for('admin_dashboard')))
            resp.set_cookie('admin_token', token, max_age=60*60*24, httponly=True)
            return resp
        flash('Invalid credentials', 'error')
    return render_template('admin/login.html')

@app.route('/admin')
@token_required
def admin_dashboard():
    cur = mysql.connection.cursor()
    cur.execute("SELECT a.*, ar.name as artist_name FROM artworks a JOIN artists ar ON a.artist_id=ar.id ORDER BY a.total_likes DESC LIMIT 5")
    top_art = cur.fetchall()
    cur.execute("SELECT p.*, ar.name as poet_name FROM poems p JOIN artists ar ON p.poet_id=ar.id ORDER BY p.total_likes DESC LIMIT 5")
    top_poems = cur.fetchall()
    cur.execute("SELECT COUNT(*) as cnt FROM artworks")
    art_count = cur.fetchone()['cnt']
    cur.execute("SELECT COUNT(*) as cnt FROM poems")
    poem_count = cur.fetchone()['cnt']
    cur.execute("SELECT SUM(total_views) as total FROM artworks")
    r = cur.fetchone()
    total_art_views = r['total'] if r['total'] else 0
    cur.execute("SELECT SUM(total_views) as total FROM poems")
    r = cur.fetchone()
    total_poem_views = r['total'] if r['total'] else 0
    cur.execute("SELECT AVG(seconds_spent) as avg_dwell FROM wander_log WHERE action='stayed'")
    r = cur.fetchone()
    avg_dwell = round(r['avg_dwell'], 1) if r['avg_dwell'] else 0
    cur.close()
    return render_template('admin/dashboard.html', top_art=top_art, top_poems=top_poems,
                           art_count=art_count, poem_count=poem_count,
                           total_art_views=total_art_views, total_poem_views=total_poem_views,
                           avg_dwell=avg_dwell)

@app.route('/admin/analytics')
@token_required
def admin_analytics():
    cur = mysql.connection.cursor()
    cur.execute("SELECT source, COUNT(*) as cnt FROM content_views GROUP BY source ORDER BY cnt DESC")
    views_by_source = cur.fetchall()
    cur.execute("""SELECT 'artwork' as type, a.title, a.total_likes, a.total_views,
                   ROUND(a.total_likes*100.0/GREATEST(a.total_views,1),1) as like_rate
                   FROM artworks a ORDER BY like_rate DESC LIMIT 10""")
    like_rates = cur.fetchall()
    cur.execute("SELECT content_type, content_id, AVG(seconds_spent) as avg_sec, COUNT(*) as cnt FROM wander_log GROUP BY content_type, content_id ORDER BY avg_sec DESC LIMIT 10")
    wander_stats = cur.fetchall()
    cur.close()
    return render_template('admin/analytics.html', views_by_source=views_by_source,
                           like_rates=like_rates, wander_stats=wander_stats)

@app.route('/admin/logout')
def admin_logout():
    resp = make_response(redirect(url_for('index')))
    resp.delete_cookie('admin_token')
    return resp

if __name__ == '__main__':
    app.run(debug=True, port=5000)
