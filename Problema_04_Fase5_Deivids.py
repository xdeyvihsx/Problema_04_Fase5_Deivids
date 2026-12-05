"""
Problema 4 - Videoteca digital: títulos populares y actuales
Curso: Fundamentos de Programación (213022) - UNAD - Fase 5 Evaluación Final POA
Estudiante: Deivids Jesús Ortega Quintero

Qué hace el programa:
  1. Guarda el catálogo de una videoteca digital en una matriz. Cada fila
     tiene este formato: [Título, Año de lanzamiento, Calificación, Género].
  2. Cuenta cuántos títulos cumplen, al mismo tiempo, dos criterios:
       - Calificación mayor o igual a un umbral definido.
       - Año de lanzamiento mayor o igual a un año límite establecido.
  3. Muestra el número total de títulos que cumplen ambos criterios.

Reglas de negocio:
  - Un título se cuenta solo si cumple los DOS criterios a la vez.
  - Si cumple solo uno de los dos, no se cuenta.
  - Una fila con datos inválidos (incompleta, año que no es entero o
    calificación fuera del rango 1 a 10) se ignora y no se cuenta.
"""

# ---------------------------------------------------------------
# DATOS Y CONSTANTES
# ---------------------------------------------------------------
# Posición de cada dato dentro de una fila de la matriz
COL_TITULO = 0
COL_ANIO = 1
COL_CALIFICACION = 2
COL_GENERO = 3

# Matriz del catálogo: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
CATALOGO = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Parasite", 2019, 8.5, "Suspenso"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Dune", 2021, 8.0, "Ciencia ficción"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Mad Max: Fury Road", 2015, 8.1, "Acción"],
    ["Spectre", 2015, 6.8, "Acción"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Barbie", 2023, 6.8, "Comedia"],
]

# Criterios definidos para el conteo
UMBRAL_CALIFICACION = 8.0
ANIO_LIMITE = 2015

# Rango válido de la calificación
CALIFICACION_MIN = 1
CALIFICACION_MAX = 10


# ---------------------------------------------------------------
# FUNCIONES
# ---------------------------------------------------------------
def es_fila_valida(fila):
    """Revisa que una fila del catálogo tenga datos utilizables.

    Parámetros:
        fila (list): [título, año, calificación, género].

    Retorna:
        bool: True si la fila tiene 4 datos, el año es entero y la
        calificación es un número entre 1 y 10; False en otro caso.
    """
    if not isinstance(fila, list) or len(fila) != 4:
        return False

    anio = fila[COL_ANIO]
    calificacion = fila[COL_CALIFICACION]

    if not isinstance(anio, int):
        return False
    if not isinstance(calificacion, (int, float)):
        return False

    return CALIFICACION_MIN <= calificacion <= CALIFICACION_MAX


def cumple_criterios(fila, umbral_calificacion, anio_limite):
    """Indica si un título cumple simultáneamente los dos criterios.

    Parámetros:
        fila (list): fila válida del catálogo.
        umbral_calificacion (float): calificación mínima aceptada.
        anio_limite (int): año de lanzamiento mínimo aceptado.

    Retorna:
        bool: True si calificación >= umbral Y año >= año límite.
    """
    return (fila[COL_CALIFICACION] >= umbral_calificacion
            and fila[COL_ANIO] >= anio_limite)


def contar_titulos(catalogo, umbral_calificacion, anio_limite):
    """Cuenta los títulos que cumplen ambos criterios.

    Parámetros:
        catalogo (list): matriz con las filas del catálogo.
        umbral_calificacion (float): calificación mínima aceptada.
        anio_limite (int): año de lanzamiento mínimo aceptado.

    Retorna:
        int: cantidad de títulos que cumplen calificación >= umbral
        y año >= año límite. Las filas inválidas no se cuentan.
    """
    contador = 0

    for fila in catalogo:
        if es_fila_valida(fila) and cumple_criterios(
                fila, umbral_calificacion, anio_limite):
            contador += 1

    return contador


def mostrar_catalogo(catalogo, umbral_calificacion, anio_limite):
    """Imprime una tabla con cada título y si cumple los criterios."""
    print(f"{'Título':<22}{'Año':<7}{'Calif.':<8}{'Género':<17}Cumple")
    print("-" * 62)

    for fila in catalogo:
        if not es_fila_valida(fila):
            print(f"Fila inválida (se ignora): {fila}")
        else:
            if cumple_criterios(fila, umbral_calificacion, anio_limite):
                resultado = "Sí"
            else:
                resultado = "No"
            print(f"{fila[COL_TITULO]:<22}{fila[COL_ANIO]:<7}"
                  f"{fila[COL_CALIFICACION]:<8.1f}{fila[COL_GENERO]:<17}"
                  f"{resultado}")


def mostrar_informe(catalogo, umbral_calificacion, anio_limite):
    """Imprime el informe completo con el total de títulos que cumplen."""
    print("--- INFORME DE LA VIDEOTECA DIGITAL ---")
    print(f"Criterios: calificación >= {umbral_calificacion} "
          f"y año de lanzamiento >= {anio_limite}")
    print()

    mostrar_catalogo(catalogo, umbral_calificacion, anio_limite)

    total = contar_titulos(catalogo, umbral_calificacion, anio_limite)
    print()
    print(f"Total de títulos que cumplen ambos criterios: {total}")


# ---------------------------------------------------------------
# PRUEBAS Y CASOS BORDE
# ---------------------------------------------------------------
def verificar(descripcion, obtenido, esperado):
    """Compara el resultado obtenido con el esperado e imprime OK o FALLO."""
    estado = "OK   " if obtenido == esperado else "FALLO"
    print(f"[{estado}] {descripcion} -> obtenido={obtenido!r}, "
          f"esperado={esperado!r}")
    return obtenido == esperado


def ejecutar_pruebas():
    """Ejecuta los casos de prueba normales, los casos borde y los datos
    inválidos (que el programa ignora sin detenerse)."""
    print("\n--- PRUEBAS ---")
    resultados = []

    # Casos normales
    resultados.append(verificar(
        "C1 Catálogo del enunciado (8.0 y 2015)",
        contar_titulos(CATALOGO, 8.0, 2015), 6))
    resultados.append(verificar(
        "C2 Otros criterios (7.0 y 2000)",
        contar_titulos(CATALOGO, 7.0, 2000), 7))
    resultados.append(verificar(
        "C3 Umbral imposible (9.5 y 2015)",
        contar_titulos(CATALOGO, 9.5, 2015), 0))
    resultados.append(verificar(
        "C4 Criterios mínimos (1 y 1900): cuentan todos",
        contar_titulos(CATALOGO, 1, 1900), 10))

    # Casos borde (límites exactos de los criterios)
    resultados.append(verificar(
        "C5 Calificación igual al umbral (8.0)",
        contar_titulos([["A", 2020, 8.0, "Drama"]], 8.0, 2015), 1))
    resultados.append(verificar(
        "C6 Calificación justo debajo (7.9)",
        contar_titulos([["A", 2020, 7.9, "Drama"]], 8.0, 2015), 0))
    resultados.append(verificar(
        "C7 Año igual al año límite (2015)",
        contar_titulos([["A", 2015, 9.0, "Drama"]], 8.0, 2015), 1))
    resultados.append(verificar(
        "C8 Año justo debajo del límite (2014)",
        contar_titulos([["A", 2014, 9.0, "Drama"]], 8.0, 2015), 0))
    resultados.append(verificar(
        "C9 Solo cumple la calificación (Inception)",
        cumple_criterios(CATALOGO[0], 8.0, 2015), False))
    resultados.append(verificar(
        "C10 Solo cumple el año (Spectre)",
        cumple_criterios(CATALOGO[7], 8.0, 2015), False))
    resultados.append(verificar(
        "C11 Catálogo vacío",
        contar_titulos([], 8.0, 2015), 0))

    # Datos inválidos (se ignoran, el programa no se detiene)
    resultados.append(verificar(
        "C12 Fila incompleta (3 datos)",
        contar_titulos([["A", 2020, 9.0]], 8.0, 2015), 0))
    resultados.append(verificar(
        "C13 Año escrito como texto",
        contar_titulos([["A", "2020", 9.0, "Drama"]], 8.0, 2015), 0))
    resultados.append(verificar(
        "C14 Calificación fuera de rango (11)",
        contar_titulos([["A", 2020, 11, "Drama"]], 8.0, 2015), 0))

    aprobadas = sum(resultados)
    print(f"\nResultado: {aprobadas} de {len(resultados)} pruebas aprobadas.")


# ---------------------------------------------------------------
# EJECUCIÓN
# ---------------------------------------------------------------
mostrar_informe(CATALOGO, UMBRAL_CALIFICACION, ANIO_LIMITE)
ejecutar_pruebas()
