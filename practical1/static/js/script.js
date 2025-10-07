// Smooth scrolling for internal links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// Navbar background change on scroll
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 100) {
        navbar.style.background = 'rgba(0,0,0,0.95)';
    } else {
        navbar.style.background = 'linear-gradient(to bottom, rgba(0,0,0,0.9), rgba(0,0,0,0))';
    }
});

// Search form enhancement
const searchInput = document.querySelector('.search-input');
if (searchInput) {
    searchInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            this.closest('form').submit();
        }
    });
}

// Add animation on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe all movie cards
document.addEventListener('DOMContentLoaded', function() {
    const movieCards = document.querySelectorAll('.movie-card');
    movieCards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(card);
    });
});

// Lazy loading for images (if added in future)
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    const images = document.querySelectorAll('img[data-src]');
    images.forEach(img => imageObserver.observe(img));
}

// Favorite toggle function
function toggleFavorite(movieId, movieTitle) {
    const btn = document.querySelector('.btn-favorite');
    const icon = document.getElementById('fav-icon');
    const text = document.getElementById('fav-text');
    const isActive = btn.classList.contains('active');
    
    const endpoint = isActive ? '/api/favorite/remove' : '/api/favorite/add';
    
    fetch(endpoint, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({id: movieId, title: movieTitle})
    }).then(response => response.json())
      .then(data => {
          if (data.success) {
              btn.classList.toggle('active');
              icon.textContent = isActive ? '🤍' : '❤️';
              text.textContent = isActive ? 'Add to Favorites' : 'Remove from Favorites';
          }
      });
}

// Rating function
function rateMovie(movieId, rating) {
    fetch('/api/rate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({id: movieId, rating: rating})
    }).then(response => response.json())
      .then(data => {
          if (data.success) {
              // Update star display
              const stars = document.querySelectorAll('.star');
              stars.forEach((star, index) => {
                  if (index < rating) {
                      star.classList.add('filled');
                  } else {
                      star.classList.remove('filled');
                  }
              });
          }
      });
}
