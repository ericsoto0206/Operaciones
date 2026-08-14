"""Módulo con las operaciones básicas de una calculadora."""


def sumar(a, b):
    """Devuelve la suma de a y b."""
    return a + b


def restar(a, b):
    """Devuelve la resta de b a a."""
    return a - b


def multiplicar(a, b):
    """Devuelve el producto de a y b."""
    return a * b


def dividir(a, b):
    """Devuelve a dividido entre b.

    Lanza ValueError si el divisor es cero.
    """
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b
