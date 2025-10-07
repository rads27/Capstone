# Netflix Movie Recommendation System

A Netflix-style movie recommendation system built with Flask and Machine Learning. This application uses content-based filtering to provide personalized movie recommendations based on genres, keywords, cast, and crew information.

## Features

- 🎬 **Smart Recommendations**: Content-based filtering using TF-IDF and cosine similarity
- 🔍 **Advanced Search**: Search movies by title with instant results
- 🎨 **Netflix-inspired UI**: Modern, responsive design with dark theme
- 📊 **Movie Details**: Comprehensive information including ratings, revenue, budget, and runtime
- 🚀 **Fast Performance**: Efficient similarity computation with scikit-learn
- 📱 **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices

## Technology Stack

- **Backend**: Flask (Python web framework)
- **ML Libraries**: scikit-learn, pandas, numpy
- **Frontend**: HTML5, CSS3, JavaScript
- **Dataset**: TMDB 5000 Movies Dataset

## Installation

1. **Clone the repository** (or navigate to the project directory)
   ```bash
   cd /home/atharva/Work/capstoneradha
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify data files**
   Ensure the following CSV files are in the `practical1/` directory:
   - `tmdb_5000_movies.csv`
   - `tmdb_5000_credits.csv`

## Usage

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Access the application**
   Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

3. **Explore features**
   - Browse popular movies on the home page
   - Search for specific movies using the search bar
   - Click on any movie to view details and get personalized recommendations

## Project Structure

```
capstoneradha/
├── app.py                      # Flask application entry point
├── recommendation_engine.py    # ML recommendation engine
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── practical1/                 # Data directory
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   ├── index.html             # Home page
│   ├── movie.html             # Movie details page
│   ├── search.html            # Search results page
│   └── 404.html               # Error page
└── static/                     # Static assets
    ├── css/
    │   └── style.css          # Main stylesheet
    └── js/
        └── script.js          # JavaScript enhancements
```

## How It Works

### Recommendation Algorithm

The system uses **content-based filtering** with the following approach:

1. **Feature Engineering**: Combines movie features (genres, keywords, cast, crew, overview) into a single "soup" string
2. **TF-IDF Vectorization**: Converts text data into numerical vectors using TF-IDF (Term Frequency-Inverse Document Frequency)
3. **Cosine Similarity**: Calculates similarity scores between movies using cosine similarity
4. **Ranking**: Returns top N most similar movies based on similarity scores

### Key Components

- **MovieRecommender Class**: Core recommendation engine that processes data and generates recommendations
- **Flask Routes**: 
  - `/` - Home page with popular movies
  - `/movie/<title>` - Movie details with recommendations
  - `/search?q=<query>` - Search functionality
  - `/api/recommendations/<title>` - API endpoint for recommendations
  - `/api/search?q=<query>` - API endpoint for search

## API Endpoints

### Get Recommendations
```
GET /api/recommendations/<movie_title>?n=10
```
Returns JSON array of recommended movies.

### Search Movies
```
GET /api/search?q=<search_query>
```
Returns JSON array of matching movies.

## Customization

### Change Number of Recommendations
Edit the `n` parameter in `app.py`:
```python
recommendations = recommender.get_recommendations(title, n=12)  # Change 12 to desired number
```

### Modify TF-IDF Parameters
Edit `recommendation_engine.py`:
```python
tfidf = TfidfVectorizer(stop_words='english', max_features=5000)  # Adjust max_features
```

## Performance

- Initial loading time: ~10-15 seconds (dataset processing)
- Recommendation generation: <1 second per request
- Supports 4800+ movies from TMDB dataset

## Future Enhancements

- [ ] Add collaborative filtering for user-based recommendations
- [ ] Implement user authentication and rating system
- [ ] Add movie trailers and posters integration
- [ ] Include genre-based filtering
- [ ] Add movie watchlist functionality
- [ ] Implement hybrid recommendation system

## Dataset Information

The application uses the TMDB 5000 Movies Dataset containing:
- 4800+ movies
- Movie metadata (title, overview, genres, keywords)
- Cast and crew information
- Budget and revenue data
- User ratings and vote counts

## Troubleshooting

**Issue**: Module not found errors
- **Solution**: Install all dependencies: `pip install -r requirements.txt`

**Issue**: CSV file not found
- **Solution**: Ensure CSV files are in the `practical1/` directory

**Issue**: Port 5000 already in use
- **Solution**: Change port in `app.py`: `app.run(debug=True, port=5001)`

## License

This project is for educational purposes. The TMDB dataset is used under fair use for learning and demonstration.

## Credits

- Dataset: The Movie Database (TMDB)
- Framework: Flask
- ML Libraries: scikit-learn, pandas, numpy
- Design Inspiration: Netflix

## Contact

For questions or suggestions, please feel free to reach out!

---

**Enjoy discovering your next favorite movie! 🎬🍿**
