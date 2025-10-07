from flask import Flask, render_template, request, jsonify, session
from recommendation_engine import MovieRecommender
from user_preferences import UserPreferences
from tmdb_images import TMDBImageFetcher
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Initialize the recommendation engine
MOVIES_PATH = 'tmdb_5000_movies.csv'
CREDITS_PATH = 'tmdb_5000_credits.csv'

print("Loading recommendation engine...")
recommender = MovieRecommender(MOVIES_PATH, CREDITS_PATH)
user_prefs = UserPreferences()
image_fetcher = TMDBImageFetcher()  # Set TMDB_API_KEY env variable to enable images
print("Recommendation engine ready!")

@app.route('/')
def index():
    """Home page with popular movies or personalized recommendations"""
    favorites = user_prefs.get_favorites()
    ratings = user_prefs.get_all_ratings()
    
    if favorites or ratings:
        # Show personalized recommendations if user has favorites/ratings
        movies = recommender.get_personalized_recommendations(favorites, ratings, n=50)
    else:
        # Show popular movies for new users
        movies = recommender.get_all_movies()
    
    return render_template('index.html', movies=movies, has_favorites=len(favorites) > 0)

@app.route('/search')
def search():
    """Search for movies"""
    query = request.args.get('q', '')
    results = recommender.search_movies(query)
    return render_template('search.html', results=results, query=query)

@app.route('/movie/<title>')
def movie_details(title):
    """Movie details page"""
    movie = recommender.get_movie_details(title)
    if movie is None:
        return render_template('404.html'), 404
    
    # Mark as watched
    user_prefs.add_watched(movie['id'], movie['title'])
    
    # Get recommendations (excluding already watched)
    watched = user_prefs.get_watched()
    recommendations = recommender.get_recommendations(title, n=12, user_watched=watched)
    
    # Check if in favorites
    favorites = user_prefs.get_favorites()
    is_favorite = movie['id'] in [f['id'] for f in favorites]
    user_rating = user_prefs.get_rating(movie['id'])
    
    # Get poster image if available
    poster_url = image_fetcher.get_cached_poster(movie['id'])
    
    return render_template('movie.html', movie=movie, recommendations=recommendations, 
                         is_favorite=is_favorite, user_rating=user_rating, poster_url=poster_url)

@app.route('/api/recommendations/<title>')
def api_recommendations(title):
    """API endpoint for recommendations"""
    n = request.args.get('n', 10, type=int)
    recommendations = recommender.get_recommendations(title, n=n)
    return jsonify(recommendations)

@app.route('/api/search')
def api_search():
    """API endpoint for search"""
    query = request.args.get('q', '')
    results = recommender.search_movies(query)
    return jsonify(results)

@app.route('/favorites')
def favorites():
    """Show user's favorite movies"""
    favorite_movies = user_prefs.get_favorites()
    return render_template('favorites.html', favorites=favorite_movies)

@app.route('/history')
def history():
    """Show user's watch history"""
    watched_movies = user_prefs.get_watched()
    return render_template('history.html', watched=watched_movies)

@app.route('/api/favorite/add', methods=['POST'])
def add_favorite():
    """Add movie to favorites"""
    data = request.json
    user_prefs.add_favorite(data['id'], data['title'])
    return jsonify({'success': True})

@app.route('/api/favorite/remove', methods=['POST'])
def remove_favorite():
    """Remove movie from favorites"""
    data = request.json
    user_prefs.remove_favorite(data['id'])
    return jsonify({'success': True})

@app.route('/api/rate', methods=['POST'])
def rate_movie():
    """Rate a movie"""
    data = request.json
    user_prefs.add_rating(data['id'], data['rating'])
    return jsonify({'success': True})

@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    """Clear all user data"""
    user_prefs.clear_history()
    return jsonify({'success': True})

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
