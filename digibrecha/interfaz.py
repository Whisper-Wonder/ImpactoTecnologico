"""Interfaz de consola: menú, validación de entradas y flujo de cada opción."""

from digibrecha import datos, logica, reportes
from digibrecha.constantes import (
    APP_NOMBRE, ARCHIVO_CSV, ARCHIVO_DATOS, ARCHIVO_REPORTE, ESCALA, NIVELES,
    OCUPACIONES, PREGUNTAS, PUNTAJE_MAXIMO, SECTORES, VERSION,
)


# ---------------------------------------------------------------- entradas ---
def pedir_texto(mensaje):
    """Pide un texto no vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("  [!] El campo no puede estar vacío.")


def pedir_entero(mensaje, minimo, maximo):
    """Pide un entero dentro de un rango; repite hasta recibir un valor válido."""
    while True:
        valor = input(mensaje).strip()
        if not valor.isdigit():
            print("  [!] Ingrese un número entero válido.")
            continue                     # alterador de bucle: vuelve a preguntar
        numero = int(valor)
        if minimo <= numero <= maximo:
            return numero
        print(f"  [!] El valor debe estar entre {minimo} y {maximo}.")


def pedir_opcion(titulo, opciones):
    """Muestra una lista numerada y devuelve la opción elegida."""
    print(f"  {titulo}")
    for numero, opcion in enumerate(opciones, start=1):
        print(f"    {numero}. {opcion}")
    eleccion = pedir_entero("  Elija una opción: ", 1, len(opciones))
    return opciones[eleccion - 1]


# ---------------------------------------------------------------- opciones ---
def registrar_participante(participantes):
    """Opción 1: aplica la encuesta y registra al participante."""
    print("\n--- NUEVO PARTICIPANTE ---")
    nombre = pedir_texto("  Nombre completo: ")
    edad = pedir_entero("  Edad (5-100): ", 5, 100)
    sector = pedir_opcion("Sector de residencia:", SECTORES)
    ocupacion = pedir_opcion("Ocupación:", OCUPACIONES)

    print("\n  ENCUESTA (0 a 4):")
    for numero, texto in enumerate(ESCALA):
        print(f"    {numero} = {texto}")

    respuestas = {}
    for clave, dimension, pregunta, _peso in PREGUNTAS:
        print(f"\n  [{dimension}] {pregunta}")
        respuestas[clave] = pedir_entero(f"  Respuesta (0-{PUNTAJE_MAXIMO}): ", 0, PUNTAJE_MAXIMO)

    nuevo = datos.crear_participante(
        datos.siguiente_id(participantes), nombre, edad, sector, ocupacion, respuestas)
    participantes.append(nuevo)
    datos.guardar_participantes(participantes, ARCHIVO_DATOS)
    print("\n  Participante registrado correctamente.")
    print(reportes.reporte_individual(nuevo))


def listar_participantes(participantes):
    """Opción 2: lista participantes, con filtro opcional por nivel."""
    if not participantes:
        print("\n  No hay participantes registrados.")
        return
    filtros = ("Todos",) + tuple(nombre for _limite, nombre in NIVELES)
    filtro = pedir_opcion("Filtrar por nivel:", filtros)

    print(f"\n  {'ID':<4}{'Nombre':<22}{'Sector':<9}{'Índice':>7}  Nivel")
    print("  " + "-" * 52)
    mostrados = 0
    for p in participantes:
        if filtro != "Todos" and p["nivel"] != filtro:
            continue                     # salta los que no cumplen el filtro
        print(f"  {p['id']:<4}{p['nombre']:<22}{p['sector']:<9}{p['indice']:>7}  {p['nivel']}")
        mostrados += 1
    print(f"\n  Total mostrados: {mostrados}")


def buscar_participante(participantes):
    """Opción 3: busca por nombre (coincidencia parcial)."""
    texto = pedir_texto("\n  Nombre a buscar: ")
    resultados = logica.buscar_por_nombre(participantes, texto)
    if not resultados:
        print("  No se encontraron coincidencias.")
        return
    for p in resultados:
        print(f"  ID {p['id']}: {p['nombre']} - índice {p['indice']} ({p['nivel']})")


def ver_reporte_individual(participantes):
    """Opción 4: muestra el reporte de un participante por su ID."""
    if not participantes:
        print("\n  No hay participantes registrados.")
        return
    id_buscado = pedir_entero("\n  ID del participante: ", 1, 999999)
    participante = logica.buscar_por_id(participantes, id_buscado)
    if participante is None:
        print("  No existe un participante con ese ID.")
    else:
        print(reportes.reporte_individual(participante))


def ver_ranking(participantes):
    """Opción 6: ranking de participantes por índice."""
    if not participantes:
        print("\n  No hay participantes registrados.")
        return
    orden = pedir_opcion("Orden del ranking:", ("Mayor a menor", "Menor a mayor"))
    lista = logica.ranking(participantes, mayor_primero=(orden == "Mayor a menor"))
    print("\n  RANKING")
    for posicion, p in enumerate(lista, start=1):
        print(f"  {posicion:>2}. {p['nombre']:<22}{p['indice']:>6}  {p['nivel']}")


def exportar(participantes):
    """Opción 7: exporta CSV y reporte de texto."""
    if not participantes:
        print("\n  No hay datos para exportar.")
        return
    reportes.exportar_csv(participantes, ARCHIVO_CSV)
    reportes.exportar_reporte(participantes, ARCHIVO_REPORTE)
    print(f"\n  Archivos generados:\n    - {ARCHIVO_CSV}\n    - {ARCHIVO_REPORTE}")


def cargar_ejemplos(participantes):
    """Opción 8: agrega participantes de demostración."""
    nuevos = datos.datos_ejemplo(datos.siguiente_id(participantes))
    participantes.extend(nuevos)
    datos.guardar_participantes(participantes, ARCHIVO_DATOS)
    print(f"\n  Se cargaron {len(nuevos)} participantes de ejemplo.")


# -------------------------------------------------------------------- menú ---
MENU = (
    "Registrar participante (aplicar encuesta)",
    "Listar participantes",
    "Buscar participante por nombre",
    "Ver reporte individual",
    "Estadísticas generales",
    "Ranking de inclusión digital",
    "Exportar CSV y reporte",
    "Cargar datos de ejemplo",
    "Reflexión: impacto tecnológico",
)


def mostrar_menu():
    """Imprime el menú principal."""
    print("\n" + "=" * 56)
    print(f"  {APP_NOMBRE} v{VERSION} - Diagnóstico de brecha digital")
    print("=" * 56)
    for numero, texto in enumerate(MENU, start=1):
        print(f"  {numero}. {texto}")
    print("  0. Salir")


def ejecutar():
    """Bucle principal del programa (estructura repetitiva WHILE)."""
    participantes = datos.cargar_participantes(ARCHIVO_DATOS)
    acciones = {
        1: registrar_participante,
        2: listar_participantes,
        3: buscar_participante,
        4: ver_reporte_individual,
        6: ver_ranking,
        7: exportar,
        8: cargar_ejemplos,
    }

    opcion = -1
    while opcion != 0:
        mostrar_menu()
        opcion = pedir_entero("\n  Seleccione una opción: ", 0, len(MENU))
        if opcion in acciones:
            acciones[opcion](participantes)
        elif opcion == 5:
            print("\n" + reportes.reporte_general(participantes))
        elif opcion == 9:
            print(reportes.texto_reflexion())
    print("\n  Gracias por usar DigiBrecha. ¡Hasta pronto!")
