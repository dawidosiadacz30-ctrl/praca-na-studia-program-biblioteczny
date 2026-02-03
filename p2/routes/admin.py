from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from models import db, User, Book, Rental

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Panel główny
@admin_bp.route('/')
def dashboard():
    return render_template('admin/dashboard.html')

# Lista użytkowników
@admin_bp.route('/users')
def user_list():
    users = User.query.all()
    return render_template('admin/user_list.html', users=users)

# Edytowanie użytkownika
@admin_bp.route('/users/edit/<int:user_id>', methods=['GET', 'POST'])
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    if request.method == 'POST':
        user.username = request.form['username']
        user.email = request.form['email']
        user.role = request.form['role']
        db.session.commit()
        flash('Użytkownik zaktualizowany!')
        return redirect(url_for('admin.user_list'))
    return render_template('admin/edit_user.html', user=user)

# Usuwanie użytkownika
@admin_bp.route('/users/delete/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    flash('Użytkownik usunięty!')
    return redirect(url_for('admin.user_list'))

# Lista książek
@admin_bp.route('/books')
def book_list():
    books = Book.query.all()
    return render_template('admin/book_list.html', books=books)

# Edytowanie książki
@admin_bp.route('/books/edit/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    if request.method == 'POST':
        book.title = request.form['title']
        book.author = request.form['author']
        book.genre = request.form['genre']
        book.year = request.form['year']
        db.session.commit()
        flash('Książka zaktualizowana!')
        return redirect(url_for('admin.book_list'))
    return render_template('admin/edit_book.html', book=book)

# Usuwanie książki
@admin_bp.route('/books/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    rentals = Rental.query.filter_by(book_id=book_id).all()
    for rental in rentals:
        db.session.delete(rental)
    db.session.delete(book)
    db.session.commit()
    flash('Książka usunięta!')
    return redirect(url_for('admin.book_list'))

# Lista wypożyczeń
@admin_bp.route('/rentals')
def rental_list():
    rentals = Rental.query.all()
    return render_template('admin/rental_list.html', rentals=rentals)

# Dodawanie książki
@admin_bp.route('/books/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        genre = request.form['genre']
        year = request.form['year']
        
        # Tworzenie nowego obiektu książki
        new_book = Book(title=title, author=author, genre=genre, year=year)
        
        # Dodawanie książki do bazy danych
        db.session.add(new_book)
        db.session.commit()
        
        flash('Książka dodana!')
        return redirect(url_for('admin.book_list'))
    
    return render_template('admin/add_book.html')

# Usuwanie wypożyczenia
@admin_bp.route('/rentals/delete/<int:rental_id>', methods=['POST'])
def delete_rental(rental_id):
    rental = Rental.query.get_or_404(rental_id)
    db.session.delete(rental)
    db.session.commit()
    flash('Wypożyczenie usunięte!')
    return redirect(url_for('admin.rental_list'))

@admin_bp.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('role', None)
    flash('Zostałeś wylogowany!')
    return redirect(url_for('main.index'))