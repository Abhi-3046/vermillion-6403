let currentPiece = null;
let viewStartTime = 0;
let sessionPiecesViewed = 0;
let revealTimeout = null;

const container = document.getElementById('wander-container');
const controls = document.getElementById('wander-controls');
const loading = document.getElementById('wander-loading');
const dotsContainer = document.getElementById('wander-dots');

async function fetchNextPiece() {
    try {
        loading.style.display = 'block';
        container.style.display = 'none';
        controls.style.display = 'none';
        
        const response = await fetch('/wander/next');
        const piece = await response.json();
        
        if (piece.error) {
            loading.textContent = "No pieces available.";
            return;
        }
        
        currentPiece = piece;
        renderPiece();
        
    } catch (error) {
        console.error('Error fetching wander piece:', error);
        loading.textContent = "Error loading piece.";
    }
}

function renderPiece() {
    loading.style.display = 'none';
    
    let html = '';
    if (currentPiece.type === 'artwork') {
        html += `<img src="${currentPiece.media}" alt="Artwork">`;
    } else {
        html += `<div class="wander-poem-text">${currentPiece.media.replace(/\n/g, '<br>')}</div>`;
    }
    
    html += `
        <div class="wander-reveal" id="wander-reveal">
            <h2>${currentPiece.title}</h2>
            <div class="wander-creator">by ${currentPiece.creator_name}</div>
            <div class="wander-meaning">${currentPiece.meaning}</div>
        </div>
    `;
    
    container.innerHTML = html;
    container.style.display = 'block';
    
    // Start view timer
    viewStartTime = Date.now();
    
    // Update dots
    sessionPiecesViewed++;
    updateDots();
    
    // Trigger 3-second reveal
    if (revealTimeout) clearTimeout(revealTimeout);
    revealTimeout = setTimeout(() => {
        document.getElementById('wander-reveal').classList.add('visible');
        controls.style.display = 'flex';
    }, 3000);
}

function updateDots() {
    const dot = document.createElement('div');
    dot.className = 'wander-dot';
    
    // Deactivate previous
    const active = dotsContainer.querySelector('.active');
    if (active) active.classList.remove('active');
    
    dot.classList.add('active');
    dotsContainer.appendChild(dot);
    
    // Keep max 15 dots
    if (dotsContainer.children.length > 15) {
        dotsContainer.removeChild(dotsContainer.firstChild);
    }
}

async function logAction(action) {
    if (!currentPiece) return;
    
    const secondsSpent = Math.floor((Date.now() - viewStartTime) / 1000);
    
    try {
        await fetch('/wander/log', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                content_type: currentPiece.type,
                content_id: currentPiece.id,
                action: action,
                seconds_spent: secondsSpent
            })
        });
    } catch (error) {
        console.error('Error logging wander action:', error);
    }
}

function nextPiece(action) {
    if (revealTimeout) clearTimeout(revealTimeout);
    logAction(action);
    fetchNextPiece();
}

function stayHere() {
    if (revealTimeout) clearTimeout(revealTimeout);
    logAction('stayed');
    
    // Navigate to detail page
    if (currentPiece.type === 'artwork') {
        window.location.href = `/artwork/${currentPiece.id}`;
    } else {
        window.location.href = `/poem/${currentPiece.id}`;
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', fetchNextPiece);
