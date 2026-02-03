from flask import Blueprint, render_template, request, redirect, url_for
from models.book import Book
from models import db

books_bp = Blueprint('books', __name__)

@books_bp.route('/')
def book_list():
    books = Book.query.all()
    return render_template('book_list.html', books=books)

@books_bp.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        genre = request.form['genre']
        year = request.form['year']
        new_book = Book(title=title, author=author, genre=genre, year=year)
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for('books.book_list'))
    return render_template('add_book.html')

@books_bp.route('/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get(book_id)
    if book:
        db.session.delete(book)
        db.session.commit()
    return redirect(url_for('books.book_list'))
