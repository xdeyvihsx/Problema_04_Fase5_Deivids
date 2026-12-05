# Videoteca digital: títulos populares y actuales

Fase 5 – Evaluación Final POA · Fundamentos de Programación (213022) · UNAD  
Estudiante: Deivids Jesús Ortega Quintero · Grupo 213022_371 · Programa: Ingeniería Multimedia

## Problema (Problema 4 del Anexo 4)

Una videoteca digital guarda su catálogo en una matriz con el formato
`[Título, Año de lanzamiento, Calificación (1 a 10), Género]`.
El programa cuenta cuántos títulos cumplen **al mismo tiempo**:

- Calificación **mayor o igual** a un umbral definido (`UMBRAL_CALIFICACION = 8.0`).
- Año de lanzamiento **mayor o igual** a un año límite (`ANIO_LIMITE = 2015`).

Y muestra el número total de títulos que cumplen ambos criterios.

## Cómo ejecutarlo

Requiere Python 3.8 o superior (no usa librerías externas):

```bash
python Problema_04_Fase5_Deivids.py
```

## Estructura del programa

| Función | Qué hace |
|---|---|
| `es_fila_valida(fila)` | Revisa que la fila tenga 4 datos, año entero y calificación entre 1 y 10 |
| `cumple_criterios(fila, umbral, anio)` | Devuelve `True` si calificación >= umbral **y** año >= año límite |
| `contar_titulos(catalogo, umbral, anio)` | Recorre la matriz con un `for` y cuenta los títulos que cumplen |
| `mostrar_catalogo(...)` / `mostrar_informe(...)` | Imprimen la tabla con la columna «Cumple» y el total |
| `ejecutar_pruebas()` | Corre 14 casos de prueba (normales, borde y datos inválidos) |

## Resultado esperado

```text
Criterios: calificación >= 8.0 y año de lanzamiento >= 2015
...
Total de títulos que cumplen ambos criterios: 6
...
Resultado: 14 de 14 pruebas aprobadas.
```

## Archivos

- `Problema_04_Fase5_Deivids.py`: código fuente completo.
