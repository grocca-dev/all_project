from flask import Flask, redirect, render_template, request
import sqlite3

from config import Config


monSite = Flask(__name__)
monSite.config.from_object(Config)


def get_db():
    db = sqlite3.connect(monSite.config["DATABASE"])
    db.row_factory = sqlite3.Row
    return db


@monSite.route("/")
def index():
    return render_template("index.html")


@monSite.route("/projet1")
def projet1():
    titre = request.args.get("titre", "")
    genre = request.args.get("genre", "")
    annee = request.args.get("annee", "")
    note = request.args.get("note", "")

    sql = "SELECT * FROM jeux WHERE 1=1"
    valeurs = []

    if titre:
        sql += " AND titre LIKE ?"
        valeurs.append("%" + titre + "%")

    if genre:
        sql += " AND genre = ?"
        valeurs.append(genre)

    if annee:
        sql += " AND annee_sortie = ?"
        valeurs.append(annee)

    if note:
        sql += " AND note >= ?"
        valeurs.append(note)

    db = get_db()

    try:
        jeux = db.execute(sql, valeurs).fetchall()
        utilisateurs = db.execute("""
            SELECT id, pseudo
            FROM utilisateurs
            ORDER BY pseudo
        """).fetchall()
    finally:
        db.close()

    return render_template(
        "home1.html",
        jeux=jeux,
        utilisateurs=utilisateurs,
        filtres={
            "titre": titre,
            "genre": genre,
            "annee": annee,
            "note": note,
        },
    )


@monSite.route("/add", methods=["POST"])
def addGame():
    user_id = request.form.get("user_id", type=int)

    if user_id is None:
        return "Choisis un utilisateur.", 400

    valeurs = (
        request.form.get("titre", ""),
        request.form.get("annee_sortie", ""),
        request.form.get("genre", ""),
        request.form.get("plateforme", ""),
        request.form.get("developpeur", ""),
        request.form.get("note", ""),
        request.form.get("statut", ""),
        request.form.get("url_jaquette", ""),
        user_id,
    )

    db = get_db()

    try:
        utilisateur = db.execute(
            "SELECT id FROM utilisateurs WHERE id = ?",
            (user_id,),
        ).fetchone()

        if utilisateur is None:
            return "Utilisateur introuvable.", 400

        db.execute("""
            INSERT INTO jeux (
                titre, annee_sortie, genre, plateforme,
                "développeur", note, statut, url_jaquette, utilisateur_id
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, valeurs)

        db.commit()
    finally:
        db.close()

    return redirect("/projet1")


@monSite.route("/top5")
def top5():
    db = get_db()

    try:
        jeux = db.execute("""
            SELECT *
            FROM jeux
            WHERE note IS NOT NULL AND note != ''
            ORDER BY CAST(note AS REAL) DESC
            LIMIT 5
        """).fetchall()
    finally:
        db.close()

    return render_template("top5.html", jeux=jeux)


@monSite.route("/modifier/<int:jeu_id>", methods=["GET", "POST"])
def modifierJeu(jeu_id):
    db = get_db()

    try:
        if request.method == "POST":
            valeurs = (
                request.form.get("titre", ""),
                request.form.get("annee_sortie", ""),
                request.form.get("genre", ""),
                request.form.get("plateforme", ""),
                request.form.get("developpeur", ""),
                request.form.get("note", ""),
                request.form.get("statut", ""),
                request.form.get("url_jaquette", ""),
                jeu_id,
            )

            db.execute("""
                UPDATE jeux
                SET titre = ?,
                    annee_sortie = ?,
                    genre = ?,
                    plateforme = ?,
                    "développeur" = ?,
                    note = ?,
                    statut = ?,
                    url_jaquette = ?
                WHERE id = ?
            """, valeurs)

            db.commit()
            return redirect("/projet1")

        jeu = db.execute(
            "SELECT * FROM jeux WHERE id = ?",
            (jeu_id,),
        ).fetchone()
    finally:
        db.close()

    if jeu is None:
        return "Jeu introuvable.", 404

    return render_template("modifier_jeu.html", jeu=jeu)


@monSite.route("/supprimer/<int:jeu_id>", methods=["POST"])
def supprimerJeu(jeu_id):
    db = get_db()

    try:
        db.execute("DELETE FROM jeux WHERE id = ?", (jeu_id,))
        db.commit()
    finally:
        db.close()

    return redirect("/projet1")


@monSite.route("/bibliotheques")
def listeBibliotheques():
    db = get_db()

    try:
        utilisateurs = db.execute("""
            SELECT utilisateurs.id,
                   utilisateurs.pseudo,
                   COUNT(jeux.id) AS nombre_jeux
            FROM utilisateurs
            LEFT JOIN jeux
                ON jeux.utilisateur_id = utilisateurs.id
            GROUP BY utilisateurs.id, utilisateurs.pseudo
            ORDER BY utilisateurs.pseudo
        """).fetchall()
    finally:
        db.close()

    return render_template(
        "bibliotheques.html",
        utilisateurs=utilisateurs
    )


@monSite.route("/bibliotheques/<pseudo>")
def bibliotheque(pseudo):
    db = get_db()

    try:
        utilisateur = db.execute(
            "SELECT id, pseudo FROM utilisateurs WHERE pseudo = ?",
            (pseudo,),
        ).fetchone()

        if utilisateur is None:
            return "Utilisateur introuvable.", 404

        jeux = db.execute("""
            SELECT jeux.*
            FROM jeux
            JOIN utilisateurs
                ON jeux.utilisateur_id = utilisateurs.id
            WHERE utilisateurs.pseudo = ?
            ORDER BY jeux.titre
        """, (pseudo,)).fetchall()
    finally:
        db.close()

    return render_template(
        "bibliotheque.html",
        jeux=jeux,
        pseudo=pseudo
    )


@monSite.route("/projet2")
def projet2():
    return render_template("home2.html")


if __name__ == "__main__":
    monSite.run(debug=True)