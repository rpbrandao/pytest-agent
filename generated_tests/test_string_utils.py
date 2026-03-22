import pytest
from examples.string_utils import (
    reverter,
    contar_palavras,
    capitalizar_palavras,
    remover_espacos,
    eh_palindromo,
    truncar,
    contar_ocorrencias,
)


# ── reverter ──────────────────────────────────

def test_reverter_string_simples():
    assert reverter("hello") == "olleh"


def test_reverter_string_vazia():
    assert reverter("") == ""


def test_reverter_unico_caractere():
    assert reverter("a") == "a"


def test_reverter_palindromo_permanece_igual():
    assert reverter("racecar") == "racecar"


@pytest.mark.parametrize("entrada,esperado", [
    ("abc", "cba"),
    ("Python", "nohtyP"),
    ("12345", "54321"),
])
def test_reverter_parametrizado(entrada, esperado):
    assert reverter(entrada) == esperado


# ── contar_palavras ───────────────────────────

def test_contar_palavras_frase_normal():
    assert contar_palavras("olá mundo") == 2


def test_contar_palavras_uma_palavra():
    assert contar_palavras("Python") == 1


def test_contar_palavras_string_vazia():
    assert contar_palavras("") == 0


def test_contar_palavras_apenas_espacos():
    assert contar_palavras("   ") == 0


def test_contar_palavras_multiplos_espacos():
    assert contar_palavras("um  dois   três") == 3


# ── capitalizar_palavras ──────────────────────

def test_capitalizar_palavras_minusculas():
    assert capitalizar_palavras("olá mundo") == "Olá Mundo"


def test_capitalizar_palavras_ja_capitalizadas():
    assert capitalizar_palavras("Python") == "Python"


def test_capitalizar_string_vazia():
    assert capitalizar_palavras("") == ""


# ── remover_espacos ───────────────────────────

def test_remover_espacos_internos_duplicados():
    assert remover_espacos("um  dois   três") == "um dois três"


def test_remover_espacos_nas_bordas():
    assert remover_espacos("  hello  ") == "hello"


def test_remover_espacos_string_sem_espacos_extras():
    assert remover_espacos("já ok") == "já ok"


def test_remover_espacos_string_vazia():
    assert remover_espacos("") == ""


# ── eh_palindromo ─────────────────────────────

def test_palindromo_simples():
    assert eh_palindromo("racecar") is True


def test_palindromo_com_espacos():
    assert eh_palindromo("A man a plan a canal Panama") is True


def test_nao_palindromo():
    assert eh_palindromo("hello") is False


def test_palindromo_unico_caractere():
    assert eh_palindromo("a") is True


def test_palindromo_string_vazia():
    assert eh_palindromo("") is True


@pytest.mark.parametrize("texto,esperado", [
    ("arara", True),
    ("ovo", True),
    ("python", False),
    ("Level", True),
])
def test_palindromo_parametrizado(texto, esperado):
    assert eh_palindromo(texto) is esperado


# ── truncar ───────────────────────────────────

def test_truncar_texto_longo():
    assert truncar("Hello World", 5) == "Hello..."


def test_truncar_texto_curto_nao_trunca():
    assert truncar("Oi", 10) == "Oi"


def test_truncar_texto_exatamente_max():
    assert truncar("abc", 3) == "abc"


def test_truncar_sufixo_customizado():
    assert truncar("Hello World", 5, "…") == "Hello…"


def test_truncar_max_len_zero():
    assert truncar("abc", 0) == "..."


def test_truncar_max_len_negativo_levanta_value_error():
    with pytest.raises(ValueError, match="não-negativo"):
        truncar("abc", -1)


# ── contar_ocorrencias ────────────────────────

def test_contar_ocorrencias_encontra_multiplas():
    assert contar_ocorrencias("banana", "a") == 3


def test_contar_ocorrencias_nao_encontra():
    assert contar_ocorrencias("hello", "z") == 0


def test_contar_ocorrencias_case_sensitive():
    assert contar_ocorrencias("Hello", "h") == 0
    assert contar_ocorrencias("Hello", "H") == 1


def test_contar_ocorrencias_busca_vazia_levanta_value_error():
    with pytest.raises(ValueError, match="vazio"):
        contar_ocorrencias("qualquer texto", "")


def test_contar_ocorrencias_substring():
    assert contar_ocorrencias("abcabc", "abc") == 2
