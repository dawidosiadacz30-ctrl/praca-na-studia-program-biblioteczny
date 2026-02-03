from flask import Blueprint, render_template, request, redirect, url_for
from models.rental import Rental
from models.book import Book
from models.user import User
from models import db
from datetime import datetime

rentals_bp = Blueprint('rentals', __name__)

@rentals_bp.route('/')
def rental_list():
    rentals = Rental.query.filter_by(is_returned=False).all()
    return render_template('rental_list.html', rentals=rentals)

@rentals_bp.route('/add', methods=['GET', 'POST'])
def add_rental():
    if request.method == 'POST':
        user_id = request.form['user_id']
        book_id = request.form['book_id']
        new_rental = Rental(user_id=user_id, book_id=book_id)
        db.session.add(new_rental)
        db.session.commit()
        return redirect(url_for('rentals.rental_list'))

    users = User.query.all()
    books = Book.query.all()
    return render_template('add_rental.html', users=users, books=books)

@rentals_bp.route('/return/<int:rental_id>', methods=['POST'])
def return_rental(rental_id):
    rental = Rental.query.get(rental_id)
    if rental and not rental.is_returned:
        rental.is_returned = True
        rental.return_date = datetime.utcnow()
        db.session.commit()
    return redirect(url_for('rentals.rental_list'))
