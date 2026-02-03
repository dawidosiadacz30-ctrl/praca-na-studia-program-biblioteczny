from flask import session, redirect, url_for, flash

def login_required(f):
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            flash('Musisz być zalogowany, aby uzyskać dostęp.')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

def admin_required(f):
    def wrapper(*args, **kwargs):
        if session.get('role') != 'admin':
            flash('Brak uprawnień do tej sekcji.')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper
