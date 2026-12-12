"""Lógica de negocio: cálculo del índice, clasificación y estadísticas."""

from digibrecha.constantes import (
    DIMENSIONES, NIVELES, PREGUNTAS, PUNTAJE_MAXIMO, RECOMENDACIONES,
)


def calcular_indice(respuestas):
    """Devuelve el índice de inclusión digital (0 a 100) ponderado por pregunta."""
    obtenido = 0.0
    maximo = 0.0
    for clave, _dimension, _texto, peso in PREGUNTAS:   # bucle FOR
        obtenido += respuestas.get(clave, 0) * peso
        maximo += PUNTAJE_MAXIMO * peso
    return round(obtenido / maximo * 100, 1)


def clasificar(indice):
    """Convierte el índice numérico en un nivel (Crítico, Bajo, Medio, Alto)."""
    for limite, nombre in NIVELES:
        if indice <= limite:
            return nombre
    return NIVELES[-1][1]


def puntaje_por_dimension(respuestas):
    """Devuelve {dimensión: porcentaje 0-100} para detectar fortalezas y debilidades."""
    obtenido = {d: 0.0 for d in DIMENSIONES}
    maximo = {d: 0.0 for d in DIMENSIONES}
    for clave, dimension, _texto, peso in PREGUNTAS:
        obtenido[dimension] += respuestas.get(clave, 0) * peso
        maximo[dimension] += PUNTAJE_MAXIMO * peso
    return {d: round(obtenido[d] / maximo[d] * 100, 1) for d in DIMENSIONES}


def dimension_mas_debil(puntajes):
    """Devuelve el nombre de la dimensión con menor porcentaje."""
    debil = None
    for dimension, valor in puntajes.items():
        if debil is None or valor < puntajes[debil]:
            debil = dimension
    return debil


def recomendar(participante):
    """Genera una lista de recomendaciones según nivel y dimensión más débil."""
    puntajes = puntaje_por_dimension(participante["respuestas"])
    debil = dimension_mas_debil(puntajes)
    consejos = [f"Prioridad ({debil}): {RECOMENDACIONES[debil]}"]

    nivel = participante["nivel"]
    if nivel == "Crítico":
        consejos.append("Incluir al participante en un programa de acompañamiento presencial.")
    elif nivel == "Bajo":
        consejos.append("Asignar un tutor digital y metas mensuales de práctica.")
    elif nivel == "Medio":
        consejos.append("Ofrecer cursos intermedios para consolidar sus habilidades.")
    else:
        consejos.append("Invitar al participante como mentor de la comunidad.")

    if participante["sector"] == "Rural" and puntajes["Acceso"] < 50:
        consejos.append("Zona rural con acceso limitado: considerar conectividad comunitaria.")
    return consejos


def buscar_por_id(participantes, id_buscado):
    """Busca un participante por su id; devuelve None si no existe."""
    encontrado = None
    for p in participantes:
        if p["id"] == id_buscado:
            encontrado = p
            break                      # alterador de bucle: se detiene al encontrarlo
    return encontrado


def buscar_por_nombre(participantes, texto):
    """Devuelve la lista de participantes cuyo nombre contiene el texto."""
    texto = texto.strip().lower()
    return [p for p in participantes if texto in p["nombre"].lower()]


def ranking(participantes, mayor_primero=True):
    """Devuelve la lista ordenada por índice."""
    return sorted(participantes, key=lambda p: p["indice"], reverse=mayor_primero)


def estadisticas(participantes):
    """Calcula totales, promedio, extremos y conteos por nivel, sector y ocupación."""
    if not participantes:
        return None

    suma = 0.0
    por_nivel = {nombre: 0 for _limite, nombre in NIVELES}
    por_sector, por_ocupacion = {}, {}
    mejor = peor = participantes[0]

    for p in participantes:
        suma += p["indice"]
        por_nivel[p["nivel"]] += 1
        por_sector[p["sector"]] = por_sector.get(p["sector"], 0) + 1
        por_ocupacion[p["ocupacion"]] = por_ocupacion.get(p["ocupacion"], 0) + 1
        if p["indice"] > mejor["indice"]:
            mejor = p
        if p["indice"] < peor["indice"]:
            peor = p

    return {
        "total": len(participantes),
        "promedio": round(suma / len(participantes), 1),
        "mejor": mejor,
        "peor": peor,
        "por_nivel": por_nivel,
        "por_sector": por_sector,
        "por_ocupacion": por_ocupacion,
    }


def promedio_por_sector(participantes):
    """Devuelve {sector: índice promedio} para comparar zonas urbanas y rurales."""
    sumas, cuentas = {}, {}
    for p in participantes:
        sumas[p["sector"]] = sumas.get(p["sector"], 0) + p["indice"]
        cuentas[p["sector"]] = cuentas.get(p["sector"], 0) + 1
    return {s: round(sumas[s] / cuentas[s], 1) for s in sumas}
