import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import ast

class MovieRecommender:
    def __init__(self, movies_path, credits_path):
        """Initialize the recommender system with movie and credits data"""
        self.movies = pd.read_csv(movies_path)
        self.credits = pd.read_csv(credits_path)
        self.similarity_matrix = None
        self.tfidf_matrix = None
        
        # Merge datasets
        self.movies = self.movies.merge(self.credits, left_on='id', right_on='movie_id', how='left')
        
        # Clean and prepare data
        self._prepare_data()
        
        # Build recommendation model
        self._build_model()
    
    def _prepare_data(self):
        """Clean and prepare the data for recommendation"""
        # Fill missing values
        self.movies['overview'] = self.movies['overview'].fillna('')
        self.movies['genres'] = self.movies['genres'].fillna('[]')
        self.movies['keywords'] = self.movies['keywords'].fillna('[]')
        self.movies['cast'] = self.movies['cast'].fillna('[]')
        self.movies['crew'] = self.movies['crew'].fillna('[]')
        
        # Parse JSON-like strings
        self.movies['genres'] = self.movies['genres'].apply(self._parse_features)
        self.movies['keywords'] = self.movies['keywords'].apply(self._parse_features)
        self.movies['cast'] = self.movies['cast'].apply(self._parse_cast)
        self.movies['director'] = self.movies['crew'].apply(self._get_director)
        
        # Create soup of features
        self.movies['soup'] = self.movies.apply(self._create_soup, axis=1)
        
    def _parse_features(self, x):
        """Parse JSON-like string and extract names"""
        try:
            data = ast.literal_eval(x)
            if isinstance(data, list):
                return ' '.join([i['name'].replace(' ', '') for i in data])
            return ''
        except:
            return ''
    
    def _parse_cast(self, x):
        """Parse cast and get top 5 actors"""
        try:
            data = ast.literal_eval(x)
            if isinstance(data, list):
                return ' '.join([i['name'].replace(' ', '') for i in data[:5]])
            return ''
        except:
            return ''
    
    def _get_director(self, x):
        """Extract director from crew"""
        try:
            data = ast.literal_eval(x)
            if isinstance(data, list):
                for i in data:
                    if i['job'] == 'Director':
                        return i['name'].replace(' ', '')
            return ''
        except:
            return ''
    
    def _create_soup(self, row):
        """Create a soup of features for each movie"""
        return (
            row['genres'] + ' ' + 
            row['keywords'] + ' ' + 
            row['cast'] + ' ' + 
            row['director'] + ' ' + 
            row['overview']
        )
    
    def _build_model(self):
        """Build TF-IDF matrix and compute cosine similarity"""
        tfidf = TfidfVectorizer(stop_words='english', max_features=5000)
        self.tfidf_matrix = tfidf.fit_transform(self.movies['soup'])
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
    
    def get_recommendations(self, title, n=10, user_watched=None):
        """Get movie recommendations based on title and optionally user watch history"""
        # Find the movie index
        idx = self.movies[self.movies['title_x'] == title].index
        
        if len(idx) == 0:
            return []
        
        idx = idx[0]
        
        # Get similarity scores
        sim_scores = list(enumerate(self.similarity_matrix[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Filter out movies user has already watched
        if user_watched:
            watched_titles = set([m['title'] for m in user_watched])
            sim_scores = [s for s in sim_scores if self.movies.iloc[s[0]]['title_x'] not in watched_titles]
        
        # Exclude the movie itself and get top N
        sim_scores = [s for s in sim_scores if s[0] != idx][:n]
        
        # Get movie indices
        movie_indices = [i[0] for i in sim_scores]
        
        # Return recommended movies
        recommendations = self.movies.iloc[movie_indices][[
            'id', 'title_x', 'overview', 'genres', 'vote_average', 
            'vote_count', 'popularity', 'release_date'
        ]].copy()
        
        recommendations.columns = ['id', 'title', 'overview', 'genres', 
                                  'vote_average', 'vote_count', 'popularity', 'release_date']
        
        return recommendations.to_dict('records')
    
    def get_personalized_recommendations(self, user_favorites, user_ratings, n=20):
        """Get personalized recommendations based on user's favorites and ratings"""
        if not user_favorites and not user_ratings:
            return self.get_all_movies()[:n]
        
        # Get indices of favorite/rated movies
        favorite_titles = [f['title'] for f in user_favorites]
        favorite_indices = self.movies[self.movies['title_x'].isin(favorite_titles)].index.tolist()
        
        if not favorite_indices:
            return self.get_all_movies()[:n]
        
        # Calculate average similarity scores for all movies
        avg_similarity = np.zeros(len(self.movies))
        
        for idx in favorite_indices:
            # Get user rating if available
            movie_id = int(self.movies.iloc[idx]['id'])
            weight = float(user_ratings.get(str(movie_id), 3)) / 5.0  # Normalize to 0-1
            
            # Add weighted similarity scores
            avg_similarity += self.similarity_matrix[idx] * weight
        
        avg_similarity = avg_similarity / len(favorite_indices)
        
        # Get top N movies (excluding favorites)
        sim_scores = list(enumerate(avg_similarity))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = [s for s in sim_scores if s[0] not in favorite_indices][:n]
        
        movie_indices = [i[0] for i in sim_scores]
        
        recommendations = self.movies.iloc[movie_indices][[
            'id', 'title_x', 'overview', 'genres', 'vote_average', 
            'vote_count', 'popularity', 'release_date'
        ]].copy()
        
        recommendations.columns = ['id', 'title', 'overview', 'genres', 
                                  'vote_average', 'vote_count', 'popularity', 'release_date']
        
        return recommendations.to_dict('records')
    
    def get_movie_details(self, title):
        """Get detailed information about a specific movie"""
        movie = self.movies[self.movies['title_x'] == title]
        
        if movie.empty:
            return None
        
        movie = movie.iloc[0]
        
        return {
            'id': int(movie['id']),
            'title': movie['title_x'],
            'overview': movie['overview'],
            'genres': movie['genres'],
            'vote_average': float(movie['vote_average']),
            'vote_count': int(movie['vote_count']),
            'popularity': float(movie['popularity']),
            'release_date': movie['release_date'],
            'budget': int(movie['budget']) if pd.notna(movie['budget']) else 0,
            'revenue': int(movie['revenue']) if pd.notna(movie['revenue']) else 0,
            'runtime': int(movie['runtime']) if pd.notna(movie['runtime']) else 0,
        }
    
    def get_all_movies(self):
        """Get list of all movies"""
        movies = self.movies[['id', 'title_x', 'overview', 'vote_average', 
                              'popularity', 'release_date']].copy()
        movies.columns = ['id', 'title', 'overview', 'vote_average', 'popularity', 'release_date']
        return movies.sort_values('popularity', ascending=False).head(50).to_dict('records')
    
    def search_movies(self, query):
        """Search movies by title"""
        if not query:
            return []
        
        query = query.lower()
        results = self.movies[
            self.movies['title_x'].str.lower().str.contains(query, na=False)
        ][['id', 'title_x', 'overview', 'vote_average', 'popularity', 'release_date']].copy()
        
        results.columns = ['id', 'title', 'overview', 'vote_average', 'popularity', 'release_date']
        return results.sort_values('popularity', ascending=False).head(20).to_dict('records')
