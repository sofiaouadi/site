from flask import Flask, request, render_template, redirect, url_for, session, flash 
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from models import db, User
import logging
import pandas as pd
import os
import sqlite3
from werkzeug.utils import secure_filename

# Initialisation de l'application
app = Flask(__name__)
app.secret_key = 'secret_key_tu_peux_modifier'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'  # Change selon ta base réelle
db.init_app(app)

# Configuration de Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Configuration des logs
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    filename='logs/app.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Charger l'utilisateur
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Page d’accueil
@app.route('/')
def home():
    return render_template('home.html')

# Page de login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = User.query.filter_by(email=email).first()
        if user and user.password == password:  # À remplacer par un hash en vrai
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Email ou mot de passe incorrect', 'danger')
    return render_template('login.html')

# Déconnexion
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Déconnecté avec succès', 'info')
    return redirect(url_for('login'))

# Dashboard après connexion
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', email=current_user.email)

@app.route('/interval')
@login_required
def interval():
    return render_template('interval.html')

# Upload fichier Excel
UPLOAD_FOLDER = "uploads"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    if request.method == 'POST':
        file = request.files.get('file')

        if file:
            chemin = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(chemin)

       # Lecture du fichier CSV ou Excel
            if file.filename.endswith('.csv'):
                df = pd.read_csv(chemin, encoding='latin1', sep=';', on_bad_lines='skip')
            elif file.filename.endswith('.xlsx'):
                df = pd.read_excel(chemin)
            else:
                flash("Format non supporté", "danger")

            # Vérifier la colonne matricule
            if 'matricule' not in df.columns:
                return "Le fichier doit contenir une colonne 'matricule'", 400
            
            # Connexion temporaire à la base SQLite
            conn = sqlite3.connect("matricules.db")
            cursor = conn.cursor()

            # Recherche des matricules
            matricules = tuple(df['matricule'].dropna().unique())
            placeholders = ','.join(['?'] * len(matricules))
            query = f"SELECT * FROM matricules WHERE matricule IN ({placeholders})"
            cursor.execute(query, matricules)
            results = cursor.fetchall()

            conn.close()
            # Passage des résultats au template
            return render_template('resultats.html', data=results)
        
    return render_template('upload.html')



# Page pour saisir un intervalle de matricules
@app.route('/range', methods=['GET', 'POST'])
@login_required
def range():
    if request.method == 'POST':
        start = request.form.get('start')
        end = request.form.get('end')
        # Traitement ici...
        flash(f"Intervalle reçu : {start} - {end}", 'success')
        # Tu peux rediriger vers une autre page ou afficher les résultats
    return render_template('range.html')

# Lancer l'application
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Crée les tables si elles n’existent pas
    app.run(debug=True, port=5001)
