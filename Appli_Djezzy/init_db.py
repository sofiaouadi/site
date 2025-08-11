from Appli_Djezzy.main import app, db
import models  # importe tes modèles (User, Employe, etc.)

with app.app_context():
    db.create_all()
    print("✅ Base de données initialisée avec succès.")
