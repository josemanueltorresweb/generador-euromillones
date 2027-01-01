"""Generador de Euromillones con filtros. Solo necesita Python 3."""

from itertools import product
from random import choice, sample

# Cada tramo aporta un número. En Python, range excluye el límite superior.
TRAMOS = [range(1, 11), range(11, 21), range(21, 31), range(31, 41), range(41, 51)]


def contar_pares(numeros):
    return sum(1 for n in numeros if n % 2 == 0)


def filtrar(pares_permitidos, minimo, maximo):
    # product forma todos los grupos posibles con un número de cada tramo.
    validas = []
    for numeros in product(*TRAMOS):
        if minimo <= sum(numeros) <= maximo:
            if contar_pares(numeros) in pares_permitidos:
                validas.append(numeros)
    return validas


def mostrar(validas):
    numeros = choice(validas)
    estrellas = sorted(sample(range(1, 13), 2))
    pares = contar_pares(numeros)
    print("\nNúmeros   ", *numeros)
    print("Estrellas ", *estrellas)
    print(f"{pares} pares y {5 - pares} impares | Suma de los números = {sum(numeros)}")


def cambiar_filtros():
    opcion = input("¿Cuántos pares? 2, 3 o Intro para ambos patrones > ").strip()
    if opcion not in ("2", "3", ""):
        raise ValueError("Elige 2, 3 o pulsa Intro.")
    pares = (int(opcion),) if opcion else (2, 3)

    print("Para una suma exacta, escribe el mismo valor en ambos límites.")
    try:
        minimo = int(input("Suma mínima [115] > ").strip() or 115)
        maximo = int(input("Suma máxima [140] > ").strip() or 140)
    except ValueError:
        raise ValueError("Escribe las sumas con números enteros.") from None
    if minimo > maximo:
        raise ValueError("La suma mínima supera a la máxima.")
    return pares, minimo, maximo


def main():
    print("EUROMILLONES | Generador por patrones")
    print("Un número por tramo:", *(f"{t.start}-{t.stop - 1}" for t in TRAMOS))
    print("Los filtros no aumentan la probabilidad de acertar.")

    # Valores de ejemplo. También puedes cambiarlos desde el menú.
    pares, minimo, maximo = (2, 3), 115, 140
    while True:
        validas = filtrar(pares, minimo, maximo)
        patron = "2 o 3" if len(pares) == 2 else str(pares[0])
        print(f"\nFiltro actual | {patron} pares | Suma de {minimo} a {maximo}")
        if not validas:
            print("No hay combinaciones con esos filtros.")
            print("Con 3 pares la suma es par. Con 2 pares la suma es impar.")
        else:
            mostrar(validas)

        while True:
            tecla = input("\n[Intro] Otra   [C] Cambiar filtros   [S] Salir > ").strip().lower()
            if tecla == "s":
                return
            if tecla == "" and validas:
                mostrar(validas)
            elif tecla == "c":
                try:
                    pares, minimo, maximo = cambiar_filtros()
                    break
                except ValueError as error:
                    print(error)
            else:
                print("Pulsa C para cambiar los filtros o S para salir.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
