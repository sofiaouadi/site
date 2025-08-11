from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# Initialisation de la base de données (sera liée à l'app Flask ailleurs)
db = SQLAlchemy()

# Modèle utilisateur
class User(UserMixin, db.Model):
    __tablename__ = 'users'  # Optionnel, mais bon pour la clarté

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

    def __repr__(self):
        return f'<User {self.email}>'
