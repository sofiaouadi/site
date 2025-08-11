# create_admin.py
'''
from werkzeug.security import generate_password_hash
from Appli_Djezzy.main import app, db
from models import User

with app.app_context():
    email = "admin@djezzy.dz"
    password = "admin123"  # mot de passe temporaire

    # Vérifie si l'utilisateur existe déjà
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        print("⚠️ L'utilisateur existe déjà.")
    else:
        hashed_password = generate_password_hash(password, method='sha256')
        new_user = User(email=email, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        print(f"✅ Admin créé avec succès : {email} / {password}")

'''

from main import app, db
from models import User

with app.app_context():
    # Crée un utilisateur admin
    admin = User(email='admin@Djezzy.dz', password='admin123')  # ⚠️ à hasher en prod
    db.session.add(admin)
    db.session.commit()
    print("Admin créé avec succès.")
