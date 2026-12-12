"""Generación de reportes en pantalla, CSV y texto plano."""

import csv
import os

from digibrecha.constantes import APP_NOMBRE, DIMENSIONES, NIVELES, REFLEXION
from digibrecha.logica import estadisticas, promedio_por_sector, puntaje_por_dimension, recomendar


def barra(porcentaje, ancho=20):
    """Dibuja una barra de texto proporcional al porcentaje (0-100)."""
    llenos = int(porcentaje / 100 * ancho)
    return "[" + "#" * llenos + "." * (ancho - llenos) + f"] {porcentaje:5.1f}%"


def reporte_individual(p):
    """Devuelve el reporte completo de un participante como texto."""
    lineas = [
        "=" * 56,
        f"  REPORTE INDIVIDUAL - {p['nombre']} (ID {p['id']})",
        "=" * 56,
        f"  Edad: {p['edad']}   Sector: {p['sector']}   Ocupación: {p['ocupacion']}",
        f"  Índice de inclusión digital: {p['indice']} / 100  ->  Nivel {p['nivel'].upper()}",
        "-" * 56,
        "  Resultado por dimensión:",
    ]
    for dimension, valor in puntaje_por_dimension(p["respuestas"]).items():
        lineas.append(f"    {dimension:<12} {barra(valor)}")
    lineas.append("-" * 56)
    lineas.append("  Recomendaciones:")
    for numero, consejo in enumerate(recomendar(p), start=1):
        lineas.append(f"    {numero}. {consejo}")
    lineas.append("=" * 56)
    return "\n".join(lineas)


def reporte_general(participantes):
    """Devuelve el resumen estadístico de toda la población evaluada."""
    datos = estadisticas(participantes)
    if datos is None:
        return "No hay participantes registrados."

    lineas = [
        "=" * 56,
        f"  {APP_NOMBRE.upper()} - REPORTE GENERAL",
        "=" * 56,
        f"  Participantes evaluados : {datos['total']}",
        f"  Índice promedio         : {datos['promedio']} / 100",
        f"  Mayor inclusión         : {datos['mejor']['nombre']} ({datos['mejor']['indice']})",
        f"  Menor inclusión         : {datos['peor']['nombre']} ({datos['peor']['indice']})",
        "-" * 56,
        "  Distribución por nivel:",
    ]
    for _limite, nombre in NIVELES:
        cantidad = datos["por_nivel"][nombre]
        porcentaje = cantidad / datos["total"] * 100
        lineas.append(f"    {nombre:<8} {cantidad:>2}  {barra(porcentaje, 15)}")

    lineas.append("-" * 56)
    lineas.append("  Índice promedio por sector (brecha urbano-rural):")
    for sector, promedio in promedio_por_sector(participantes).items():
        lineas.append(f"    {sector:<8} {barra(promedio)}")

    lineas.append("-" * 56)
    lineas.append("  Participantes por ocupación:")
    for ocupacion, cantidad in datos["por_ocupacion"].items():
        lineas.append(f"    {ocupacion:<14} {cantidad}")
    lineas.append("=" * 56)
    return "\n".join(lineas)


def exportar_csv(participantes, ruta):
    """Exporta la tabla de participantes a CSV (abre en Excel)."""
    carpeta = os.path.dirname(ruta)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)
    columnas = ["id", "nombre", "edad", "sector", "ocupacion"] + list(DIMENSIONES) + ["indice", "nivel"]
    with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.writer(archivo, delimiter=";")
        escritor.writerow(columnas)
        for p in participantes:
            por_dim = puntaje_por_dimension(p["respuestas"])
            fila = [p["id"], p["nombre"], p["edad"], p["sector"], p["ocupacion"]]
            fila += [por_dim[d] for d in DIMENSIONES]
            fila += [p["indice"], p["nivel"]]
            escritor.writerow(fila)


def exportar_reporte(participantes, ruta):
    """Guarda el reporte general en un archivo de texto."""
    carpeta = os.path.dirname(ruta)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write(reporte_general(participantes) + "\n")


def texto_reflexion():
    """Devuelve la reflexión sobre el impacto tecnológico para mostrar en pantalla."""
    return "\n".join(["", "  REFLEXIÓN: IMPACTO Y PROYECCIÓN", "  " + "-" * 40]
                     + ["  " + linea for linea in REFLEXION] + [""])
