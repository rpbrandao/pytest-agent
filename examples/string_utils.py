"""
examples/string_utils.py
String utility functions used to demonstrate the pytest agent.
"""


def reverter(texto: str) -> str:
    """Return the reversed version of a string."""
    return texto[::-1]


def contar_palavras(texto: str) -> int:
    """
    Count the number of words in a string.

    Returns 0 for empty or whitespace-only strings.
    """
    if not texto or not texto.strip():
        return 0
    return len(texto.split())


def capitalizar_palavras(texto: str) -> str:
    """Return the string with every word's first letter capitalised."""
    return texto.title()


def remover_espacos(texto: str) -> str:
    """Remove all leading, trailing, and internal duplicate spaces."""
    return " ".join(texto.split())


def eh_palindromo(texto: str) -> bool:
    """
    Check if a string is a palindrome (case-insensitive, ignores spaces).

    Examples:
        "racecar" → True
        "A man a plan a canal Panama" → True
        "hello" → False
    """
    limpo = texto.lower().replace(" ", "")
    return limpo == limpo[::-1]


def truncar(texto: str, max_len: int, sufixo: str = "...") -> str:
    """
    Truncate text to max_len characters, appending sufixo if truncated.

    Raises:
        ValueError: If max_len is negative.
    """
    if max_len < 0:
        raise ValueError("max_len deve ser não-negativo")
    if len(texto) <= max_len:
        return texto
    return texto[:max_len] + sufixo


def contar_ocorrencias(texto: str, busca: str) -> int:
    """
    Count how many times busca appears in texto (case-sensitive).

    Raises:
        ValueError: If busca is empty.
    """
    if not busca:
        raise ValueError("O termo de busca não pode ser vazio")
    return texto.count(busca)
