# main.py

import os
from paquetes import Paquete
from envios import EnvioDB

DB_NAME = "ruta_optima.db"

def crear_base_datos():
    if not os.path.exists(DB_NAME):
        print("📁 Creando base de datos...")
    db = EnvioDB(DB_NAME)
    db.crear_tabla()


def registrar_envio():
    try:
        peso = float(input("Ingrese peso (kg): "))
        if peso <= 0:
            print("❌ El peso debe ser positivo")
            return

        destino = input("Ingrese destino: ").strip()
        if destino == "":
            print("❌ Destino no válido")
            return

        paquete = Paquete(peso, destino)
        costo = paquete.calcular_costo()

        db = EnvioDB(DB_NAME)
        db.insertar(peso, destino, paquete.tipo, costo)

        print(f"✅ Registrado: {paquete.tipo} - ${costo}")

    except ValueError:
        print("❌ Error: ingrese un número válido")


def ver_envios():
    db = EnvioDB(DB_NAME)
    datos = db.consultar()

    print("\n📦 MANIFIESTO DE ENVÍOS:")
    for d in datos:
        print(d)


def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar envío")
        print("2. Ver envíos")
        print("3. Salir")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registrar_envio()
        elif opcion == "2":
            ver_envios()
        elif opcion == "3":
            break
        else:
            print("❌ Opción inválida")


if __name__ == "__main__":
    crear_base_datos()
    menu()