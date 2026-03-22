import pytest
from examples.math_utils import soma, subtracao, multiplicacao, divisao, potencia, media, fatorial


# ── soma ──────────────────────────────────────

def test_soma_dois_positivos():
    assert soma(2, 3) == 5


def test_soma_dois_negativos():
    assert soma(-1, -2) == -3


def test_soma_com_zero():
    assert soma(0, 5) == 5


def test_soma_floats():
    assert soma(1.5, 2.5) == pytest.approx(4.0)


@pytest.mark.parametrize("a,b,esperado", [
    (1, 1, 2),
    (10, 5, 15),
    (-3, 3, 0),
    (100, -50, 50),
    (0, 0, 0),
])
def test_soma_parametrizado(a, b, esperado):
    assert soma(a, b) == esperado


# ── subtracao ─────────────────────────────────

def test_subtracao_positivos():
    assert subtracao(5, 3) == 2


def test_subtracao_resultado_negativo():
    assert subtracao(3, 5) == -2


def test_subtracao_mesmo_valor():
    assert subtracao(7, 7) == 0


def test_subtracao_com_zero():
    assert subtracao(10, 0) == 10


# ── multiplicacao ─────────────────────────────

def test_multiplicacao_positivos():
    assert multiplicacao(4, 3) == 12


def test_multiplicacao_por_zero():
    assert multiplicacao(9999, 0) == 0


def test_multiplicacao_negativos():
    assert multiplicacao(-2, -3) == 6


def test_multiplicacao_positivo_negativo():
    assert multiplicacao(5, -2) == -10


# ── divisao ───────────────────────────────────

def test_divisao_normal():
    assert divisao(10, 2) == pytest.approx(5.0)


def test_divisao_resultado_float():
    assert divisao(7, 2) == pytest.approx(3.5)


def test_divisao_por_um():
    assert divisao(42, 1) == pytest.approx(42.0)


def test_divisao_por_zero_levanta_value_error():
    with pytest.raises(ValueError, match="Divisão por zero"):
        divisao(10, 0)


def test_divisao_zero_pelo_numero():
    assert divisao(0, 5) == pytest.approx(0.0)


# ── potencia ──────────────────────────────────

def test_potencia_inteiros_positivos():
    assert potencia(2, 3) == 8


def test_potencia_expoente_zero():
    assert potencia(99, 0) == 1


def test_potencia_base_zero():
    assert potencia(0, 5) == 0


def test_potencia_expoente_um():
    assert potencia(7, 1) == 7


def test_potencia_expoente_float_levanta_type_error():
    with pytest.raises(TypeError, match="inteiro"):
        potencia(2, 2.5)


# ── media ─────────────────────────────────────

def test_media_lista_simples():
    assert media([1, 2, 3]) == pytest.approx(2.0)


def test_media_elemento_unico():
    assert media([10]) == pytest.approx(10.0)


def test_media_com_floats():
    assert media([1.0, 2.0, 3.0, 4.0]) == pytest.approx(2.5)


def test_media_lista_vazia_levanta_value_error():
    with pytest.raises(ValueError, match="vazia"):
        media([])


def test_media_com_elemento_invalido_levanta_type_error():
    with pytest.raises(TypeError, match="números"):
        media([1, "dois", 3])


# ── fatorial ──────────────────────────────────

def test_fatorial_zero():
    assert fatorial(0) == 1


def test_fatorial_um():
    assert fatorial(1) == 1


def test_fatorial_cinco():
    assert fatorial(5) == 120


def test_fatorial_dez():
    assert fatorial(10) == 3628800


def test_fatorial_negativo_levanta_value_error():
    with pytest.raises(ValueError, match="negativos"):
        fatorial(-1)


def test_fatorial_float_levanta_type_error():
    with pytest.raises(TypeError, match="inteiro"):
        fatorial(3.5)


@pytest.mark.parametrize("n,esperado", [
    (0, 1),
    (1, 1),
    (2, 2),
    (3, 6),
    (4, 24),
    (6, 720),
])
def test_fatorial_parametrizado(n, esperado):
    assert fatorial(n) == esperado
