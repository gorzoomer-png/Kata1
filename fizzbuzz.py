"""
fizzbuzz.py — Kata 1: FizzBuzz Pro

Módulo que implementa una versión parametrizable del clásico FizzBuzz.
"""


def fizzbuzz(n: int, div3: int = 3, div5: int = 5) -> list[str | int]:
    """Genera la secuencia FizzBuzz del 1 al n de forma parametrizable.

    Recorre los enteros del 1 al n (inclusive) y aplica las siguientes reglas
    en orden de prioridad:

    1. Si el número es múltiplo de *div3* **y** de *div5*  → "FizzBuzz"
    2. Si el número es múltiplo solo de *div3*             → "Fizz"
    3. Si el número es múltiplo solo de *div5*             → "Buzz"
    4. En cualquier otro caso                              → el número entero

    Args:
        n:    Límite superior de la secuencia (debe ser >= 1).
        div3: Divisor para "Fizz". Por defecto 3.
        div5: Divisor para "Buzz". Por defecto 5.

    Returns:
        Lista de longitud *n* cuyos elementos son cadenas ("Fizz", "Buzz" o
        "FizzBuzz") o enteros, según las reglas descritas.

    Raises:
        ValueError: Si *n* es menor que 1.

    Examples:
        >>> fizzbuzz(15)
        [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz',
         11, 'Fizz', 13, 14, 'FizzBuzz']

        >>> fizzbuzz(10, div3=2, div5=5)
        [1, 'Fizz', 3, 'Fizz', 'Buzz', 'Fizz', 7, 'Fizz', 9, 'FizzBuzz']
    """
    if n < 1:
        raise ValueError(
            f"El parámetro 'n' debe ser mayor o igual a 1. Valor recibido: {n}"
        )

    resultado: list[str | int] = []

    for numero in range(1, n + 1):
        es_multiplo_div3 = numero % div3 == 0
        es_multiplo_div5 = numero % div5 == 0

        if es_multiplo_div3 and es_multiplo_div5:
            resultado.append("FizzBuzz")
        elif es_multiplo_div3:
            resultado.append("Fizz")
        elif es_multiplo_div5:
            resultado.append("Buzz")
        else:
            resultado.append(numero)

    return resultado


if __name__ == "__main__":
    # Demostración rápida con los valores por defecto
    secuencia = fizzbuzz(20)
    print("FizzBuzz del 1 al 20:")
    for elemento in secuencia:
        print(elemento)
