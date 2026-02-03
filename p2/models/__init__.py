from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import modeli
from models.book import Book
from models.user import User
from models.rental import Rental

__all__ = ['db', 'Book', 'User', 'Rental']
