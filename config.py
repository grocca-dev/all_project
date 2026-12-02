# SQLite

import os

class Config:
    DATABASE = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        "instance", # On cherche notre dossier instance
        "gameshelf.sqlite" # On cherche notre fichier sqlite
    )