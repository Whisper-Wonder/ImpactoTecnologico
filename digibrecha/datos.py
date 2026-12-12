"""Persistencia: lectura y escritura de participantes en JSON y datos de ejemplo."""

import json
import os
from datetime import date

from digibrecha.constantes import PREGUNTAS
from digibrecha.logica import calcular_indice, clasificar


def cargar_participantes(ruta):
    """Lee la lista de participantes; si el archivo no existe devuelve []."""
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, OSError):
        print("  [!] No se pudo leer el archivo de datos; se inicia vacío.")
        return []


def guardar_participantes(participantes, ruta):
    """Guarda la lista completa en formato JSON legible."""
    carpeta = os.path.dirname(ruta)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(participantes, archivo, ensure_ascii=False, indent=2)


def siguiente_id(participantes):
    """Devuelve el próximo identificador disponible."""
    mayor = 0
    for p in participantes:
        if p["id"] > mayor:
            mayor = p["id"]
    return mayor + 1


def crear_participante(id_, nombre, edad, sector, ocupacion, respuestas):
    """Construye el diccionario de un participante con su índice y nivel calculados."""
    indice = calcular_indice(respuestas)
    return {
        "id": id_,
        "nombre": nombre,
        "edad": edad,
        "sector": sector,
        "ocupacion": ocupacion,
        "respuestas": respuestas,
        "indice": indice,
        "nivel": clasificar(indice),
        "fecha": date.today().isoformat(),
    }


# Datos de demostración: (nombre, edad, sector, ocupación, 8 respuestas 0-4)
_EJEMPLOS = (
    ("María Andrade", 19, "Urbano", "Estudiante", (4, 4, 4, 3, 3, 4, 2, 3)),
    ("José Quishpe", 47, "Rural", "Independiente", (1, 2, 1, 1, 0, 0, 1, 1)),
    ("Lucía Torres", 34, "Urbano", "Empleado", (4, 3, 3, 3, 4, 2, 3, 3)),
    ("Carlos Villa", 68, "Rural", "Adulto mayor", (0, 1, 0, 0, 0, 0, 0, 1)),
    ("Ana Morocho", 28, "Rural", "Empleado", (2, 3, 2, 2, 2, 1, 2, 2)),
    ("Diego Paredes", 22, "Urbano", "Estudiante", (4, 4, 3, 4, 3, 4, 3, 2)),
    ("Rosa Chicaiza", 55, "Urbano", "Independiente", (3, 2, 1, 2, 2, 0, 1, 1)),
    ("Pedro Salazar", 41, "Rural", "Empleado", (2, 2, 2, 1, 1, 1, 1, 2)),
)


def datos_ejemplo(primer_id=1):
    """Genera participantes de demostración para probar el sistema."""
    lista = []
    for numero, fila in enumerate(_EJEMPLOS, start=primer_id):
        nombre, edad, sector, ocupacion, valores = fila
        claves = [pregunta[0] for pregunta in PREGUNTAS]
        respuestas = dict(zip(claves, valores))
        lista.append(crear_participante(numero, nombre, edad, sector, ocupacion, respuestas))
    return lista
