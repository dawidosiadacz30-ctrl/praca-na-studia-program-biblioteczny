from flask import Blueprint, render_template, request, redirect, url_for, session
from models import User, Book, Rental
from models import db
from datetime import datetime

users_bp = Blueprint('users', __name__)

@users_bp.route('/')
def user_list():
    users = User.query.all()
    return render_template('user_list.html', users=users)

@users_bp.route('/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        role = request.form['role']
        password = request.form['password']
        
        new_user = User(username=username, email=email, role=role)
        new_user.set_password(password)
        
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('users.user_list'))
    return render_template('add_user.html')

@users_bp.route('/delete/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    user = User.query.get(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
    return redirect(url_for('users.user_list'))

@users_bp.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    user = User.query.get(session['user_id'])
    books = Book.query.all()
    rentals = Rental.query.filter_by(user_id=user.id, is_returned=False).all()  # Wypożyczenia użytkownika
    
    return render_template('users/dashboard.html', user=user, books=books, rentals=rentals)


@users_bp.route('/rent/<int:book_id>', methods=['POST'])
def rent_book(book_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    book = Book.query.get_or_404(book_id)

    existing_rental = Rental.query.filter_by(user_id=user.id, book_id=book.id, is_returned=False).first()
    if existing_rental:
        return redirect(url_for('users.dashboard'))  # Jeśli książka już wypożyczona, wracamy na dashboard

    rental = Rental(user_id=user.id, book_id=book.id)
    db.session.add(rental)
    db.session.commit()

    return redirect(url_for('users.dashboard'))


@users_bp.route('/rentals')
def rental_list():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    user = User.query.get(session['user_id'])
    rentals = Rental.query.filter_by(user_id=user.id, is_returned=False).all()

    return render_template('users/rental_list.html', rentals=rentals)

@users_bp.route('/return/<int:rental_id>', methods=['POST'])
def return_book(rental_id):
    rental = Rental.query.get_or_404(rental_id)

    if rental.user_id != session['user_id']:
        return redirect(url_for('users.rental_list'))

    rental.is_returned = True
    rental.return_date = datetime.utcnow()
    db.session.commit()

    return redirect(url_for('users.rental_list'))
