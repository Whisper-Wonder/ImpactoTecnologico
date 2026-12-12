# DigiBrecha

**Sistema de diagnóstico del impacto tecnológico y la brecha digital**

> Proyecto Integrador — *El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas*

| | |
|---|---|
| **Nombre del proyecto** | DigiBrecha v1.0 |
| **Integrantes** | [Nombre y apellido del integrante 1] · [Nombre y apellido del integrante 2] |
| **Asignatura** | [Nombre de la asignatura] — UIDE |
| **Fecha** | 11 de diciembre de 2026 |

## Objetivo del sistema

Medir el nivel de inclusión digital de las personas de una comunidad mediante una encuesta corta,
calcular un **índice de 0 a 100**, clasificarlo en un nivel (Crítico, Bajo, Medio o Alto) y generar
**recomendaciones y estadísticas** que ayuden a decidir acciones para reducir la brecha digital.

## Funcionalidades

1. **Registrar participante**: aplica una encuesta de 8 preguntas (acceso, habilidades, uso y seguridad).
2. **Listar participantes** con filtro por nivel.
3. **Buscar** por nombre (coincidencia parcial).
4. **Reporte individual** con resultado por dimensión y recomendaciones personalizadas.
5. **Estadísticas generales**: promedio, distribución por nivel, brecha urbano-rural y ocupación.
6. **Ranking** de mayor a menor (o inverso).
7. **Exportar** los datos a CSV (Excel) y un reporte en texto.
8. **Cargar datos de ejemplo** para probar el sistema.
9. **Reflexión** sobre el impacto de la tecnología y su proyección.

## Cómo ejecutarlo

Requiere **Python 3.9 o superior**. No usa librerías externas.

```bash
git clone <URL-DEL-REPOSITORIO>
cd DigiBrecha
python main.py
```

Sugerencia para una primera prueba: elegir la opción **8** (datos de ejemplo) y luego **5** (estadísticas).

Pruebas automáticas:

```bash
python -m unittest discover tests
```

## Estructura del repositorio

```
DigiBrecha/
├── main.py                  # punto de entrada
├── digibrecha/
│   ├── constantes.py        # encuesta (tuplas), niveles, recomendaciones (diccionario)
│   ├── logica.py            # índice, clasificación, estadísticas, ranking, búsqueda
│   ├── datos.py             # persistencia JSON y datos de ejemplo
│   ├── reportes.py          # reportes en pantalla, CSV y TXT
│   └── interfaz.py          # menú de consola y validación de entradas
├── tests/test_logica.py     # pruebas unitarias
├── data/                    # archivos generados (JSON, CSV, reporte)
└── docs/diagramas/          # casos de uso, flujo, arquitectura y cronograma
```

## Diagramas

| Diagrama | Archivo |
|---|---|
| Casos de uso | `docs/diagramas/01_casos_de_uso.png` |
| Diagrama de flujo | `docs/diagramas/02_diagrama_de_flujo.png` |
| Arquitectura por capas | `docs/diagramas/03_arquitectura.png` |
| Cronograma (8 semanas) | `docs/diagramas/04_cronograma.png` |

## Contenidos de la asignatura aplicados

| Unidad | Contenido | Dónde se aplica |
|---|---|---|
| 1 | Resolución de problemas, entorno y depuración | Planificación, pruebas unitarias, Git/GitHub |
| 2 | Variables, tipos de datos, operadores, algoritmos y diagramas de flujo | `logica.py`, carpeta `docs/diagramas` |
| 3 | Condicionales y bucles (`if`, `while`, `for`, `break`, `continue`) | `clasificar()`, `pedir_entero()`, `listar_participantes()` |
| 4 | Tuplas, listas, diccionarios y funciones con parámetros | `constantes.py`, `datos.py`, todo el código |

## Licencia

Proyecto académico con fines educativos.
