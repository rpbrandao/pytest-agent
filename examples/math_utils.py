"""
examples/math_utils.py
Simple mathematical utility functions used to demonstrate the pytest agent.
"""


def soma(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtracao(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiplicacao(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divisao(a: float, b: float) -> float:
    """
    Return the division of a by b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b


def potencia(base: float, expoente: int) -> float:
    """
    Return base raised to the power of expoente.

    Raises:
        TypeError: If expoente is not an integer.
    """
    if not isinstance(expoente, int):
        raise TypeError("O expoente deve ser um número inteiro")
    return base ** expoente


def media(numeros: list) -> float:
    """
    Return the arithmetic mean of a list of numbers.

    Raises:
        ValueError: If the list is empty.
        TypeError: If any element is not a number.
    """
    if not numeros:
        raise ValueError("A lista não pode ser vazia")
    if not all(isinstance(n, (int, float)) for n in numeros):
        raise TypeError("Todos os elementos devem ser números")
    return sum(numeros) / len(numeros)


def fatorial(n: int) -> int:
    """
    Return the factorial of n.

    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("n deve ser um número inteiro")
    if n < 0:
        raise ValueError("Fatorial não definido para números negativos")
    if n == 0:
        return 1
    return n * fatorial(n - 1)
