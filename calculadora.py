"""Operações básicas da calculadora."""


def somar(a: float, b: float) -> float:
    """Retorna a soma de a e b."""
    return a + b


def subtrair(a: float, b: float) -> float:
    """Retorna a - b."""
    return a - b


def multiplicar(a: float, b: float) -> float:
    """Retorna o produto de a e b."""
    return a * b


def dividir(a: float, b: float) -> float:
    """Retorna a / b.

    Levanta ZeroDivisionError com uma mensagem clara se b for zero.
    """
    if b == 0:
        raise ZeroDivisionError("O divisor não pode ser zero.")
    return a / b


def potencia(base: float, expoente: float) -> float:
    """Retorna base elevada ao expoente."""
    return base ** expoente
