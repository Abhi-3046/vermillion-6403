// Navbar scroll effect
window.addEventListener('scroll', () => {
    const navbar = document.getElementById('navbar');
    if (window.scrollY > 20) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});

// Like toggle functionality
async function toggleLike(contentType, contentId, btnElement, isDetail = false) {
    try {
        const response = await fetch('/like', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                content_type: contentType,
                content_id: contentId
            })
        });
        
        const data = await response.json();
        
        if (data.liked) {
            btnElement.classList.add('liked');
            // update SVG fill
            btnElement.querySelector('svg').setAttribute('fill', 'currentColor');
        } else {
            btnElement.classList.remove('liked');
            // update SVG fill
            btnElement.querySelector('svg').setAttribute('fill', 'none');
        }
        
        // Update count
        const countSpan = btnElement.querySelector('.like-count');
        if (countSpan) {
            countSpan.textContent = data.count;
        }

    } catch (error) {
        console.error('Error toggling like:', error);
    }
}

// Log view functionality
async function logView(contentType, contentId, source) {
    try {
        await fetch('/view', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                content_type: contentType,
                content_id: contentId,
                source: source
            })
        });
    } catch (error) {
        console.error('Error logging view:', error);
    }
}

// Fade-in animation on page load
document.addEventListener('DOMContentLoaded', () => {
    // Make all fade-in elements visible on page load
    const fadeInElements = document.querySelectorAll('.fade-in');
    fadeInElements.forEach(element => {
        // Use requestAnimationFrame to ensure the element is rendered before adding the class
        requestAnimationFrame(() => {
            element.classList.add('visible');
        });
    });
});
