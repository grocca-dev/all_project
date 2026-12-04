
from flask import Flask, render_template, jsonify
import requests
import sqlite3
from config import Config

monSite = Flask(__name__)
monSite.config.from_object(Config)

@monSite.route("/")
def index():
    return render_template("index.html")

@monSite.route("/projet1")
def projet1():
    return render_template("home1.html")

@monSite.route("/projet2")
def projet2():
    return render_template("home2.html")

# Connexion à la base de données
def get_db():
    return sqlite3.connect(monSite.config["DATABASE"])


# Connexion à la DB SQLite
@monSite.route("/dbroute")
def dbroute():

    db = get_db()
    cursor = db.cursor()

    # Récupérer toutes les données de la table jeux
    cursor.execute("""
        SELECT * FROM jeux;
    """)

    # Récupérer les données
    datas = cursor.fetchall()

    # Récupérer les noms des colonnes
    colonnes = [description[0] for description in cursor.description]

    # Convertir les données en JSON
    resultats = [dict(zip(colonnes, ligne)) for ligne in datas]

    db.close()

    # Retourner les données au format JSON
    return jsonify(resultats)


monSite.run(debug=True)
