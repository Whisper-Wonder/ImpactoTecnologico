# DigiBrecha

**Sistema de diagnóstico del impacto tecnológico y la brecha digital**

> Proyecto Integrador — *El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas*

| | |
|---|---|
| **Nombre del proyecto** | DigiBrecha v1.0 |
| **Integrantes** | Paul Chicaiza |
| **Asignatura** | Lógica de Programacion — UIDE |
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

## Introducción
Las nuevas tecnologías han cambiado la manera en que las personas estudian, trabajan, se comunican y acceden a servicios básicos. Los trámites en línea, la educación virtual, el comercio electrónico y el trabajo remoto son hoy parte de la vida cotidiana. Sin embargo, estos beneficios no llegan por igual a todos: el acceso a internet, la disponibilidad de dispositivos y las habilidades digitales varían según la zona de residencia, la edad y la ocupación.
Este proyecto integra los contenidos de las cuatro unidades de la asignatura resolución de problemas, manejo de datos y algoritmos, lógica de programación y estructuras de datos con funciones para construir DIGI-Brecha, un sistema en Python que mide el nivel de inclusión digital de una comunidad, genera recomendaciones personalizadas y produce estadísticas útiles para la toma de decisiones.
El documento presenta la descripción del problema, la planificación, la relación del trabajo con los contenidos del curso, la explicación del sistema desarrollado y una reflexión sobre el impacto y el futuro de la tecnología en la sociedad.

## Descripción del problema.

La transformación digital puede ampliar oportunidades, pero también profundiza la desigualdad cuando una parte de la población no cuenta con acceso, habilidades o seguridad para usar la tecnología. A este fenómeno se le conoce como brecha digital. Las organizaciones sociales, los gobiernos locales y los centros educativos necesitan conocer con claridad quiénes están en desventaja y en qué aspecto (conectividad, manejo de herramientas, uso de servicios o seguridad) para dirigir mejor sus programas de capacitación.
Actualmente este diagnóstico suele hacerse en hojas de papel o en planillas sueltas, lo que hace lento el análisis, favorece errores de cálculo y dificulta comparar grupos. La necesidad específica es contar con una herramienta simple que aplique una encuesta estandarizada, calcule un resultado objetivo y entregue un reporte comprensible.

## Objetivo General
Desarrollar un sistema informático en Python que diagnostique el nivel de inclusión digital de las personas y analice la brecha existente en una comunidad.


## Planificación del proyecto.

El proyecto se desarrolló siguiendo los pasos de resolución de problemas vistos en clase: identificar el problema, analizarlo, diseñar la solución, implementarla y probarla. El cronograma distribuye el trabajo en las ocho semanas del curso, alineado con los temas de la asignatura.

## Reflexión del impacto tecnológico

Construir DIGI-Brecha permitió ver que la tecnología no es neutral en sus efectos: ofrece oportunidades enormes, pero también puede ampliar desigualdades si no se la acompaña de acceso, formación y políticas de inclusión.
Beneficios. La tecnología permite estudiar a distancia, realizar trámites sin desplazarse, acceder a información, emprender y trabajar de forma remota. Los sistemas informáticos, además, reducen errores y tiempo en tareas repetitivas como calcular y comparar resultados.
Riesgos y responsabilidades. Quien carece de conectividad o de habilidades queda fuera de esos beneficios. También existen riesgos de fraude, desinformación y pérdida de privacidad. En nuestro propio sistema esto se traduce en una responsabilidad concreta: DIGI-Brecha guarda nombres y datos personales, por lo que en un uso real habría que pedir el consentimiento de los participantes, proteger los archivos y, cuando sea posible, trabajar con identificadores anónimos.
Proyección. A futuro, el sistema podría evolucionar hacia una aplicación web o móvil que funcione sin conexión para llegar a zonas rurales, incorporar tableros de datos para gobiernos locales y utilizar inteligencia artificial para sugerir planes de capacitación personalizados. Cualquier mejora debería mantener el mismo principio: usar la tecnología para incluir, y no para excluir.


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


## Conclusiones.

•	El problema de la brecha digital pudo modelarse con datos sencillos (tuplas, listas y diccionarios) y resolverse con un algoritmo claro y verificable.
•	Diseñar primero los diagramas facilitó la programación y la organización del código en módulos con responsabilidades definidas.
•	Las condicionales, los bucles y las funciones permitieron un programa robusto: valida entradas, evita errores y puede ampliarse sin reescribirse.
•	El uso de pruebas y de GitHub aportó confianza y trazabilidad al desarrollo.
•	La tecnología solo genera impacto social positivo cuando se acompaña de acceso, capacitación y uso responsable.


## Licencia

Proyecto académico con fines educativos.
