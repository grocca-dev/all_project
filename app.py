from flask import Flask, render_template, jsonify
import requests
import sqlite3 # On importe le connecteur à SQLite
from config import Config # On importe notre fichier config.py, pour éviter de polluer notre app.py

monSite = Flask(__name__) # Constructeur du site avec Flask
monSite.config.from_object(Config) # "Flask, prends toutes les variables dans la classe Config et ajoute-les à la configuration de mon monSitelication"

# Connexion à la page index.html

@monSite.route("/")
def index():
    return render_template("index.html")

# Creer le fichier automatiquement
def get_db():
    # Si le fichier existe, on se connecte
    # Si le fichier n'existe pas, on le crée ainsi, et on se connecte
    return sqlite3.connect(monSite.config["gameshelf"])

# Connexion à la DB SQLite
@monSite.route("/dbroute")
def index():
    db = get_db()

    cursor = db.cursor()

    # """...""" -> Pour pouvoir ecrire du texte sur plusieurs lignes
    cursor.execute("""
            CREATE TABLE utilisateurs (
            id integer PRIMARY KEY,
            pseudo VARCHAR(100)
        """)
    
    # On recupere toutes ces données dans une variable
    datas = cursor.fetchall()

    # commit : ctrl + S (save). close : on ferme la DB proprement
    db.commit()
    db.close()

    # On retrourne la variable contenant toutes nos données. On peut donc sortir cette fonction de la route actuelle, et simplement appeler cette fonction dans une autre page si on le souhaite (comme on le fait pour getdb() )
    return str(datas)