import sqlite3
from pathlib import Path


PATH_DB = Path(__file__).resolve().parent / (r"C:\SQLite_Project\Rexon_DB\rexon_metals.db")

def get_connection():
    return sqlite3.connect(PATH_DB)