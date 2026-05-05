from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory, abort
from functools import wraps
import os

app = Flask(__name__)
app.secret_key = 'ducai_secret_key_change_in_production'

# Admin credentials (in a real app, never hardcode these)
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'admin'

# Path for internal documents
INTERNAL_DOCS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'internal_docs')


def login_required(f):
    """Decorator to require admin login for protected routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/')
def index():
    """Welcome / home page."""
    return render_template('index.html')


@app.route('/about')
def about():
    """About Us page."""
    return render_template('about.html')


@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    """Hidden admin login page."""
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            error = 'Invalid credentials'
    return render_template('admin_login.html', error=error)


@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    """Admin dashboard (after login)."""
    return render_template('admin_dashboard.html')


@app.route('/admin/logout')
def admin_logout():
    """Log out admin."""
    session.pop('admin_logged_in', None)
    return redirect(url_for('index'))


@app.route('/admin/internal-document')
@login_required
def internal_document():
    """Internal Document page - lists downloadable files."""
    try:
        files = os.listdir(INTERNAL_DOCS_PATH)
        files = [f for f in files if os.path.isfile(os.path.join(INTERNAL_DOCS_PATH, f))]
    except FileNotFoundError:
        files = []
    return render_template('internal_document.html', files=files)


@app.route('/admin/internal-document/download/<path:filename>')
@login_required
def download_file(filename):
    """Download a file from the internal documents folder."""
    # Basic protection against path traversal
    if '..' in filename or filename.startswith('/'):
        abort(404)
    return send_from_directory(INTERNAL_DOCS_PATH, filename, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
