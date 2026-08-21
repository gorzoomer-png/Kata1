# Kata 1: FizzBuzz Pro

## Descripción

Implementación parametrizable del clásico problema **FizzBuzz** en Python.

La función `fizzbuzz(n, div3=3, div5=5)` recibe un entero `n` y devuelve una lista con los números del `1` al `n` aplicando las siguientes reglas:

| Condición | Valor en la lista |
|---|---|
| Múltiplo de `div3` **y** `div5` | `"FizzBuzz"` |
| Múltiplo solo de `div3` | `"Fizz"` |
| Múltiplo solo de `div5` | `"Buzz"` |
| Ninguna de las anteriores | El número entero |

Si `n < 1`, la función lanza un `ValueError`.

## Requisitos

- Python **3.10** o superior (se usan type hints con `list[str | int]`).
- No requiere librerías externas.

## Cómo ejecutarlo

```bash
# Clonar o descargar el repositorio y entrar al directorio
cd "Kata 1"

# Ejecutar la demostración incluida en el módulo
python fizzbuzz.py
```

### Ejemplo de uso desde otro script o la terminal interactiva

```python
from fizzbuzz import fizzbuzz

# Uso estándar
print(fizzbuzz(15))
# [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']

# Divisores personalizados
print(fizzbuzz(10, div3=2, div5=5))
# [1, 'Fizz', 3, 'Fizz', 'Buzz', 'Fizz', 7, 'Fizz', 9, 'FizzBuzz']

# Manejo de error
fizzbuzz(0)  # → ValueError: El parámetro 'n' debe ser mayor o igual a 1...
```

## Estructura del proyecto

```
Kata 1/
├── fizzbuzz.py   # Módulo principal con la función fizzbuzz()
└── README.md     # Este archivo
```

## Autor

Desarrollado como solución a la **Kata 1** de la materia *Programación Avanzada*.
