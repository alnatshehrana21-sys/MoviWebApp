import os
import requests
from flask import Flask, render_template, request, redirect, url_for
from models import db, User, Movie
from data_manager import DataManager

app = Flask(__name__)

# --- Configuration ---
basedir = os.path.abspath(os.path.dirname(__file__))
data_dir = os.path.join(basedir, 'data')
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(data_dir, 'movies.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
data_manager = DataManager()
OMDB_API_KEY = "ba8866e7"


# --- Routes ---

@app.route('/')
def index():
    """Home page showing user cards"""
    users = data_manager.get_users()
    return render_template('index.html', users=users)


@app.route('/add_user', methods=['POST'])
def add_user():
    """Handles adding a new user from the bottom form"""
    name = request.form.get('name')
    if name:
        data_manager.create_user(name)
    return redirect(url_for('index'))


@app.route('/users/<int:user_id>')
def user_movies(user_id):
    """Displays the movie grid for a specific user"""
    user = User.query.get_or_404(user_id)
    movies = data_manager.get_movies(user_id)
    return render_template('movies.html', user=user, movies=movies)


@app.route('/users/<int:user_id>/add_movie', methods=['POST'])
def add_movie(user_id):
    """Fetches OMDb info with optional year"""
    title = request.form.get('title')
    year = request.form.get('year')

    url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t={title}"
    if year:
        url += f"&y={year}"

    res = requests.get(url).json()
    if res.get("Response") == "True":
        new_movie = Movie(
            name=res.get("Title"),
            director=res.get("Director"),
            year=int(res.get("Year")[:4]) if res.get("Year") != "N/A" else 0,
            poster_url=res.get("Poster"),
            user_id=user_id
        )
        data_manager.add_movie(new_movie)
    return redirect(url_for('user_movies', user_id=user_id))


@app.route('/users/<int:user_id>/update_movie/<int:movie_id>', methods=['POST'])
def update_movie(user_id, movie_id):
    """Updates movie name from the card input"""
    new_name = request.form.get('name')
    data_manager.update_movie(movie_id, new_name)
    return redirect(url_for('user_movies', user_id=user_id))


@app.route('/users/<int:user_id>/delete_movie/<int:movie_id>', methods=['POST'])
def delete_movie(user_id, movie_id):
    """Deletes the movie"""
    data_manager.delete_movie(movie_id)
    return redirect(url_for('user_movies', user_id=user_id))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)