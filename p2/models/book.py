from sqlalchemy import Column, Integer, String
from models import db

class Book(db.Model):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    author = Column(String(100), nullable=False)
    genre = Column(String(50), nullable=False)
    year = Column(Integer, nullable=True)
    rentals = db.relationship('Rental', lazy=True)
    
    def __repr__(self):
        return f"<Book {self.title} by {self.author}>"
