from flask import Flask, render_template
from models import db
from routes.books import books_bp
from routes.users import users_bp
from routes.rentals import rentals_bp
from routes.reports import reports_bp
from routes.auth import auth_bp
from routes.main import main_bp
from routes.admin import admin_bp

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteka.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'bolo'

db.init_app(app)

@app.route('/')
def home():
    return render_template('index.html')

# Rejestracja blueprintów
app.register_blueprint(books_bp, url_prefix='/books')
app.register_blueprint(users_bp, url_prefix='/users')
app.register_blueprint(rentals_bp, url_prefix='/rentals')
app.register_blueprint(reports_bp, url_prefix='/reports')
app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(admin_bp)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
