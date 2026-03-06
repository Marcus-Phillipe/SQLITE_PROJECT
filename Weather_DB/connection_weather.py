import sqlite3
from pathlib import Path

PATH_DB = Path(__file__).resolve().parent / (r"C:\SQLite_Project\Weather_DB\weather_stations.db")

def get_connection():
    return sqlite3.connect(PATH_DB)