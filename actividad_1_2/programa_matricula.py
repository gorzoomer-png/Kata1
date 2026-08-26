"""Validador de matrículas incorporado desde un repositorio externo.

Formato válido: tres letras mayúsculas seguidas de cinco dígitos.
"""


def es_matricula_valida(matricula: str) -> bool:
    """Devuelve True cuando *matricula* cumple el formato requerido."""
    return (
        len(matricula) == 8
        and matricula[:3].isalpha()
        and matricula[:3].isupper()
        and matricula[3:].isdigit()
    )


def main() -> None:
    matricula = input("Ingresa tu matrícula: ").strip()

    if es_matricula_valida(matricula):
        print("Matrícula válida")
    else:
        print(
            "Matrícula inválida: deben ser 8 caracteres, "
            "las primeras 3 letras mayúsculas seguidas de 5 números."
        )


if __name__ == "__main__":
    main()
