import sqlite3
from sqlite3 import Error

def create_connection():
    try:
        connection = sqlite3.connect('ecg_prediction.db')
        return connection
    except Error as e:
        print(f"Error connecting to SQLite: {e}")
        return None

def insert_prediction(feature_values, predicted_class, probability, model_used):
    connection = create_connection()
    if connection is None:
        return False
    
    try:
        cursor = connection.cursor()
        query = """
        INSERT INTO predictions (feature_values, predicted_class, probability, model_used)
        VALUES (?, ?, ?, ?)
        """
        cursor.execute(query, (feature_values, predicted_class, probability, model_used))
        connection.commit()
        return True
    except Error as e:
        print(f"Error inserting prediction: {e}")
        return False
    finally:
        if connection:
            connection.close()

def create_table():
    connection = create_connection()
    if connection is None:
        return False
    
    try:
        cursor = connection.cursor()
        query = """
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY,
            feature_values TEXT,
            predicted_class TEXT,
            probability REAL,
            model_used TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor.execute(query)
        connection.commit()
        return True
    except Error as e:
        print(f"Error creating table: {e}")
        return False
    finally:
        if connection:
            connection.close()