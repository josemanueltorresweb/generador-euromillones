# Generador de Euromillones

Proyecto educativo de Python para explorar la combinatoria y generar ejemplos de combinaciones de Euromillones con filtros configurables.

## Características

- Cinco números distintos: uno por cada tramo de diez, del 1 al 50.
- Dos estrellas distintas del 1 al 12.
- Paridad: dos o tres números pares.
- Suma configurable (por defecto, entre 115 y 140).
- Menú interactivo para generar otra combinación y cambiar los filtros.

## Requisitos y uso

Python 3. No requiere dependencias externas.

```bash
python euromillones.py
```

- Intro: otra combinación.
- C: cambiar filtros.
- S: salir.

Para una suma exacta, introduce el mismo valor en el mínimo y el máximo.

## Pruebas

```bash
python -m unittest -v
```

## Nota matemática

El programa elige aleatoriamente entre combinaciones que cumplen los filtros. En un sorteo justo, cada combinación válida de cinco números y dos estrellas tiene la misma probabilidad de ganar. Los filtros no permiten predecir el resultado ni aumentan la probabilidad individual de acertar. Proyecto exclusivamente educativo.

Desarrollado como ejercicio de aprendizaje de Python y estadística.
