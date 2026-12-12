"""Constantes del sistema: encuesta, niveles, recomendaciones y textos fijos.

Las estructuras inmutables se guardan en TUPLAS (no deben cambiar mientras
corre el programa) y las que se consultan por clave en DICCIONARIOS.
"""

APP_NOMBRE = "DigiBrecha"
VERSION = "1.0"
ARCHIVO_DATOS = "data/participantes.json"
ARCHIVO_CSV = "data/participantes.csv"
ARCHIVO_REPORTE = "data/reporte_general.txt"

# Dimensiones evaluadas por la encuesta (tupla inmutable)
DIMENSIONES = ("Acceso", "Habilidades", "Uso", "Seguridad")

# Cada pregunta: (clave, dimensión, texto, peso)
PREGUNTAS = (
    ("acceso_internet", "Acceso", "¿Con qué frecuencia dispone de internet estable en su hogar?", 3.0),
    ("acceso_dispositivo", "Acceso", "¿Con qué frecuencia puede usar un computador o celular propio?", 2.0),
    ("hab_ofimatica", "Habilidades", "¿Qué tan bien maneja herramientas como Word, Excel o el correo?", 2.0),
    ("hab_busqueda", "Habilidades", "¿Qué tan bien busca y verifica información en internet?", 2.0),
    ("uso_tramites", "Uso", "¿Con qué frecuencia realiza trámites o pagos en línea?", 2.0),
    ("uso_educacion", "Uso", "¿Con qué frecuencia usa plataformas educativas o de capacitación?", 2.0),
    ("seg_claves", "Seguridad", "¿Con qué frecuencia usa contraseñas seguras y distintas por cuenta?", 1.5),
    ("seg_fraude", "Seguridad", "¿Qué tan capaz es de reconocer mensajes o correos fraudulentos?", 1.5),
)

# Escala de respuesta: la posición en la tupla es el puntaje (0 a 4)
ESCALA = ("Nunca / Nada", "Rara vez / Poco", "A veces / Regular",
          "Casi siempre / Bien", "Siempre / Muy bien")
PUNTAJE_MAXIMO = len(ESCALA) - 1

# Niveles de inclusión digital: (límite superior del índice, nombre)
NIVELES = ((25, "Crítico"), (50, "Bajo"), (75, "Medio"), (100, "Alto"))

SECTORES = ("Urbano", "Rural")
OCUPACIONES = ("Estudiante", "Empleado", "Independiente", "Adulto mayor", "Otro")

# Recomendación principal según la dimensión más débil (diccionario)
RECOMENDACIONES = {
    "Acceso": "Gestionar puntos de internet comunitario y préstamo de dispositivos.",
    "Habilidades": "Participar en talleres de alfabetización digital y ofimática básica.",
    "Uso": "Practicar trámites y cursos en línea con acompañamiento guiado.",
    "Seguridad": "Capacitarse en ciberseguridad: contraseñas, phishing y privacidad.",
}

REFLEXION = (
    "Las nuevas tecnologías transforman la forma de estudiar, trabajar y acceder a servicios.",
    "Sin embargo, quien no tiene acceso ni habilidades digitales queda excluido de esas oportunidades.",
    "Medir la brecha digital es el primer paso para diseñar acciones de inclusión.",
    "A futuro, el sistema podría integrar inteligencia artificial para recomendar planes personalizados,",
    "paneles de datos para gobiernos locales y encuestas móviles que funcionen sin conexión.",
)
