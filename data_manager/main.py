"""DataManager connected with the db for MovieApp"""
from models import db, User, Movie

class DataManager:
    """Methods for CRUD operations"""

    def create_user(self, name: str):
        """Create a new user"""
        try:
            new_user = User(name=name)
            db.session.add(new_user)
            db.session.commit()
            return True
        except Exception as e:
            print(f"Error creating user: {e}")
            return False

    def get_users(self):
        """Get all users"""
        try:
            return db.session.query(User).all()
        except Exception as e:
            print(f"Error getting users: {e}")
            return []

    def get_movies(self, user_id: int):
        """Get all movies for a specific user"""
        try:
            return db.session.query(Movie).filter_by(user_id=user_id).all()
        except Exception as e:
            print(f"Error getting movies: {e}")
            return []

    def add_movie(self, movie: Movie):
        """Adds a movie object to the database"""
        try:
            db.session.add(movie)
            db.session.commit()
            return True
        except Exception as e:
            print(f"Error adding movie: {e}")
            return False

    def update_movie(self, movie_id: int, new_title: str):
        """Updates a movie's title"""
        try:
            selected_movie = db.session.query(Movie).get(movie_id)
            if selected_movie:
                selected_movie.name = new_title  # Fixed trailing period error
                db.session.commit()
                return True
            return False
        except Exception as e:
            print(f"Error updating movie: {e}")
            return False

    def delete_movie(self, movie_id: int):
        """Delete a movie"""
        try:
            movie = db.session.query(Movie).get(movie_id)
            if movie:
                db.session.delete(movie)
                db.session.commit()
                return True
            return False
        except Exception as e:
            print(f"Error deleting movie: {e}")
            return False