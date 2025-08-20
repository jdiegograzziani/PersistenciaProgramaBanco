import os
import json

ARCHIVO_CLIENTES = "clientes.json"
ARCHIVO_PRESTAMOS = "prestamos.json"

# Funcion para iniciar archivos
def iniciar_archivo(ARCHIVO_CLIENTES, ARCHIVO_PRESTAMOS):
    if not os.path.exists(ARCHIVO_CLIENTES):
        with open(ARCHIVO_CLIENTES, "w", encoding="utf-8") as archivo:
            json.dump({}, archivo, indent=4)
    if not os.path.exists(ARCHIVO_PRESTAMOS):
        with open(ARCHIVO_PRESTAMOS, "w", encoding="utf-8") as archivo:
            json.dump({}, archivo, indent=4)

# Funcion para guardar datos
def guardar_datos(clientes, prestamos):
    with open(ARCHIVO_CLIENTES, "w", encoding="utf-8") as archivo:
        json.dump(clientes, archivo, indent=4)
    with open(ARCHIVO_PRESTAMOS, "w", encoding="utf-8") as archivo:
        json.dump(prestamos, archivo, indent=4)
    print(f"Lista de Clientes y Prestamos Actualizada!")

def cargar_datos():
    try:
        with open(ARCHIVO_CLIENTES, "r", encoding="utf-8") as archivo:
            clientes = json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        clientes = {}
        
    try:
        with open(ARCHIVO_PRESTAMOS, "r", encoding="utf-8") as archivo:
            prestamos = json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        prestamos = {}
    return clientes, prestamos
        
        
            
