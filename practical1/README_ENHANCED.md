# 🎬 Netflix Movie Recommendation System - ENHANCED

A Netflix-style movie recommendation system with **collaborative filtering** and **movie posters**!

## ✨ New Features

### 1. **User-Based Recommendations (Collaborative Filtering)**
- ❤️ **Add movies to favorites** - Click the heart button
- ⭐ **Rate movies** (1-5 stars) - Your ratings improve recommendations
- 📜 **Watch history** - Automatically tracks movies you view
- 🎯 **Personalized homepage** - Shows recommendations based on YOUR favorites and ratings

### 2. **Movie Posters (Optional)**
- Get real movie posters from TMDB API
- Just set your API key and images will appear automatically

### 3. **Smart Filtering**
- Won't recommend movies you've already watched
- Recommendations adapt to your taste over time

## 🚀 Quick Start

### 1. Install Dependencies
```bash
cd /home/atharva/Work/capstoneradha/practical1
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run the Application
```bash
./run.sh
```

Or manually:
```bash
cd /home/atharva/Work/capstoneradha/practical1
source venv/bin/activate
python app.py
```

### 3. Open in Browser
```
http://localhost:5000
```

## 🎨 How to Use

### Getting Personalized Recommendations

1. **Browse movies** on the homepage
2. **Click any movie** to view details
3. **Add to favorites** ❤️ by clicking the heart button
4. **Rate the movie** ⭐⭐⭐⭐⭐ (1-5 stars)
5. **Go back to homepage** - Now you'll see personalized picks!

### The More You Interact, The Better!

- Add **5-10 favorites** for best results
- **Rate movies** to fine-tune recommendations
- Higher-rated movies have more influence on recommendations

### Navigation

- **Home** 🏠 - Personalized recommendations (or popular movies if new user)
- **Favorites** ❤️ - Your favorite movies
- **History** 📜 - Movies you've viewed
- **Search** 🔍 - Find specific movies

## 🖼️ Adding Movie Posters

### Get a FREE TMDB API Key

1. Go to https://www.themoviedb.org/
2. Create a free account
3. Go to Settings → API
4. Request an API key (it's instant!)

### Set Your API Key

**Option 1: Environment Variable**
```bash
export TMDB_API_KEY="your_api_key_here"
./run.sh
```

**Option 2: Update tmdb_images.py**
```python
image_fetcher = TMDBImageFetcher(api_key='your_api_key_here')
```

**Posters will then automatically download and cache!**

## 🧠 How It Works

### Content-Based Filtering (Original)
- Analyzes movie features: genres, keywords, cast, crew, overview
- Uses TF-IDF vectorization
- Calculates cosine similarity between movies

### Collaborative Filtering (NEW!)
- Learns YOUR preferences from favorites and ratings
- Calculates weighted average of similar movies
- Higher-rated favorites have stronger influence
- Filters out movies you've already seen

### The Algorithm:
1. Takes your favorite movies
2. Finds similar movies using content-based filtering
3. Weights them by your ratings (1-5 stars)
4. Averages similarity scores
5. Returns top recommendations (excluding watched)

## 📁 Project Structure

```
practical1/
├── app.py                      # Flask app with new routes
├── recommendation_engine.py    # ML engine with collaborative filtering
├── user_preferences.py         # NEW - Manages user data
├── tmdb_images.py             # NEW - Fetches movie posters
├── user_data.json             # NEW - Your preferences (auto-created)
├── run.sh                     # Startup script
├── requirements.txt           # Dependencies
├── README_ENHANCED.md         # This file
├── tmdb_5000_movies.csv       # Movie dataset
├── tmdb_5000_credits.csv      # Credits dataset
├── templates/
│   ├── base.html             # Updated with new nav
│   ├── index.html            # Shows personalized picks
│   ├── movie.html            # NEW - Has favorite/rating buttons
│   ├── favorites.html        # NEW - Your favorites page
│   ├── history.html          # NEW - Watch history page
│   ├── search.html
│   └── 404.html
├── static/
│   ├── css/
│   │   └── style.css         # NEW - Styles for buttons & pages
│   ├── js/
│   │   └── script.js         # NEW - Interactive features
│   └── posters/              # NEW - Cached movie posters
└── venv/                     # Virtual environment
```

## 🎯 API Endpoints

### User Preferences
- `POST /api/favorite/add` - Add to favorites
- `POST /api/favorite/remove` - Remove from favorites
- `POST /api/rate` - Rate a movie
- `POST /api/clear-history` - Clear all data

### Pages
- `GET /` - Home (personalized if you have favorites)
- `GET /movie/<title>` - Movie details (auto-adds to history)
- `GET /favorites` - Your favorites
- `GET /history` - Watch history
- `GET /search?q=<query>` - Search results

## 💡 Tips

### For Best Recommendations:
1. **Add diverse favorites** - Mix genres
2. **Rate honestly** - Your ratings matter!
3. **Rate 5-15 movies** minimum
4. **Higher ratings = stronger influence**

### Reset Recommendations:
- Go to History page
- Click "Clear History"
- Start fresh!

### Performance:
- User data stored in `user_data.json`
- Recommendations calculate instantly
- Poster images cached locally
- No database needed!

## 🔧 Troubleshooting

### No personalized recommendations?
- Add some favorites first! ❤️
- Rate a few movies ⭐
- Then refresh the homepage

### Recommendations not changing?
- Try rating movies differently
- Add more diverse favorites
- Clear history and start over

### No movie posters?
- Set your TMDB API key (see above)
- Check internet connection
- Posters are optional - app works without them

## 📊 Example Usage

```python
# This happens automatically:

# When you view a movie:
user_prefs.add_watched(movie_id, movie_title)

# When you favorite:
user_prefs.add_favorite(movie_id, movie_title)

# When you rate:
user_prefs.add_rating(movie_id, rating)  # 1-5

# Get personalized recommendations:
favorites = user_prefs.get_favorites()
ratings = user_prefs.get_all_ratings()
recs = recommender.get_personalized_recommendations(favorites, ratings, n=20)
```

## 🎊 Features Summary

✅ Content-based recommendation engine  
✅ Collaborative filtering with user preferences  
✅ Favorite movies system  
✅ Star rating system (1-5)  
✅ Watch history tracking  
✅ Personalized homepage  
✅ Smart filtering (no duplicate recommendations)  
✅ Movie poster integration (optional)  
✅ Netflix-inspired UI  
✅ Fully responsive design  
✅ Search functionality  
✅ API endpoints for integration  

## 🎓 Learning Points

This project demonstrates:
- **Hybrid recommendation systems** (content + collaborative)
- **User preference tracking**
- **RESTful API design**
- **External API integration** (TMDB)
- **Local caching strategies**
- **Interactive web applications**
- **Machine learning in production**

---

**Built with ❤️ using Flask, scikit-learn, and pandas**

Enjoy your personalized movie recommendations! 🍿
