# envios.py

import sqlite3

class EnvioDB:

    def __init__(self, db_name):
        self.db_name = db_name

    def conectar(self):
        return sqlite3.connect(self.db_name)

    def crear_tabla(self):
        conn = self.conectar()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS envios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            peso REAL,
            destino TEXT,
            tipo TEXT,
            costo REAL
        )
        """)

        conn.commit()
        conn.close()

    def insertar(self, peso, destino, tipo, costo):
        conn = self.conectar()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO envios (peso, destino, tipo, costo)
        VALUES (?, ?, ?, ?)
        """, (peso, destino, tipo, costo))

        conn.commit()
        conn.close()

    def consultar(self):
        conn = self.conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM envios ORDER BY peso DESC")
        datos = cursor.fetchall()

        conn.close()
        return datos