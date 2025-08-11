import sqlite3

# Connexion / création du fichier
conn = sqlite3.connect("matricules.db")
cursor = conn.cursor()

# Création de la table
cursor.execute("""
CREATE TABLE matricules (
    matricule TEXT PRIMARY KEY,
    nom TEXT,
    prenom TEXT,
    date_naissance TEXT,
    departement TEXT,
    poste TEXT
)
""")

# Insertion de quelques données exemples
data = [
    ("M001", "Dupont", "Jean", "1985-03-15", "Informatique", "Développeur"),
    ("M002", "Martin", "Sophie", "1990-07-22", "RH", "Responsable RH"),
    ("M003", "Durand", "Paul", "1988-11-05", "Finance", "Comptable")
]
cursor.executemany("INSERT INTO matricules VALUES (?, ?, ?, ?, ?, ?)", data)

conn.commit()
conn.close()

print("Base matricules.db créée avec succès !")
