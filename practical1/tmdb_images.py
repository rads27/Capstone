import requests
import os
from pathlib import Path

class TMDBImageFetcher:
    """Fetch movie posters from TMDB API"""
    
    def __init__(self, api_key=None):
        # You can get a free API key from https://www.themoviedb.org/settings/api
        self.api_key = api_key or os.getenv('TMDB_API_KEY', '')
        self.base_url = "https://api.themoviedb.org/3"
        self.image_base_url = "https://image.tmdb.org/t/p/w500"
        self.cache_dir = Path('static/posters')
        self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def search_movie(self, title, year=None):
        """Search for a movie by title and get TMDB data"""
        if not self.api_key:
            return None
        
        try:
            url = f"{self.base_url}/search/movie"
            params = {
                'api_key': self.api_key,
                'query': title
            }
            if year:
                params['year'] = year
            
            response = requests.get(url, params=params, timeout=5)
            if response.status_code == 200:
                results = response.json().get('results', [])
                if results:
                    return results[0]  # Return first match
        except:
            pass
        return None
    
    def get_poster_url(self, tmdb_id):
        """Get poster URL for a movie"""
        if not self.api_key:
            return None
        
        try:
            url = f"{self.base_url}/movie/{tmdb_id}"
            params = {'api_key': self.api_key}
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                poster_path = data.get('poster_path')
                if poster_path:
                    return f"{self.image_base_url}{poster_path}"
        except:
            pass
        return None
    
    def download_poster(self, poster_url, movie_id):
        """Download and cache poster image"""
        try:
            response = requests.get(poster_url, timeout=10)
            if response.status_code == 200:
                file_path = self.cache_dir / f"{movie_id}.jpg"
                with open(file_path, 'wb') as f:
                    f.write(response.content)
                return str(file_path)
        except:
            pass
        return None
    
    def get_cached_poster(self, movie_id):
        """Check if poster is already cached"""
        file_path = self.cache_dir / f"{movie_id}.jpg"
        if file_path.exists():
            return f"/static/posters/{movie_id}.jpg"
        return None
