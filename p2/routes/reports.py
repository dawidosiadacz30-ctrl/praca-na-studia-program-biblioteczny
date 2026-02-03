from flask import Blueprint, render_template
from models import db, Book, User, Rental
from sqlalchemy.sql import func

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')

@reports_bp.route('/')
def report_list():
    # 1. Popularność książek
    book_popularity = db.session.query(
        Book.title, func.count(Rental.id).label('rental_count')
    ).join(Rental, Book.id == Rental.book_id).group_by(Book.title).all()

    # 2. Historia wypożyczeń ostatnie 10
    rental_history = db.session.query(
        Rental.id, Book.title, User.username, Rental.rental_date, Rental.return_date
    ).join(Book).join(User).order_by(Rental.rental_date.desc()).limit(10).all()

    # 3. Aktywność użytkowników
    user_activity = db.session.query(
        User.username, func.count(Rental.id).label('rental_count')
    ).join(Rental, User.id == Rental.user_id).group_by(User.username).all()

    return render_template('report.html', 
                           book_popularity=book_popularity,
                           rental_history=rental_history,
                           user_activity=user_activity)
