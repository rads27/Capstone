import json
import os
from datetime import datetime

class UserPreferences:
    """Manage user watch history and preferences for collaborative filtering"""
    
    def __init__(self, data_file='user_data.json'):
        self.data_file = data_file
        self.user_data = self._load_data()
    
    def _load_data(self):
        """Load user data from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {'watched': [], 'ratings': {}, 'favorites': []}
        return {'watched': [], 'ratings': {}, 'favorites': []}
    
    def _save_data(self):
        """Save user data to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.user_data, f, indent=2)
    
    def add_watched(self, movie_id, movie_title):
        """Add a movie to watched history"""
        if movie_id not in [m['id'] for m in self.user_data['watched']]:
            self.user_data['watched'].append({
                'id': movie_id,
                'title': movie_title,
                'timestamp': datetime.now().isoformat()
            })
            self._save_data()
    
    def add_rating(self, movie_id, rating):
        """Rate a movie (1-5 stars)"""
        self.user_data['ratings'][str(movie_id)] = rating
        self._save_data()
    
    def add_favorite(self, movie_id, movie_title):
        """Add movie to favorites"""
        if movie_id not in [m['id'] for m in self.user_data['favorites']]:
            self.user_data['favorites'].append({
                'id': movie_id,
                'title': movie_title
            })
            self._save_data()
    
    def remove_favorite(self, movie_id):
        """Remove movie from favorites"""
        self.user_data['favorites'] = [
            m for m in self.user_data['favorites'] if m['id'] != movie_id
        ]
        self._save_data()
    
    def get_watched(self):
        """Get list of watched movies"""
        return self.user_data['watched']
    
    def get_favorites(self):
        """Get list of favorite movies"""
        return self.user_data['favorites']
    
    def get_rating(self, movie_id):
        """Get rating for a specific movie"""
        return self.user_data['ratings'].get(str(movie_id))
    
    def get_all_ratings(self):
        """Get all ratings"""
        return self.user_data['ratings']
    
    def clear_history(self):
        """Clear all user data"""
        self.user_data = {'watched': [], 'ratings': {}, 'favorites': []}
        self._save_data()
