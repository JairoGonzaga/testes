import pytest

from alvo import monotonic


# R1 — A lista é monotonicamente crescente ou decrescente => True
# Exemplos da docstring


def test_r1_exemplo_crescente_da_docstring():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_nao_monotonico_da_docstring():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_decrescente_da_docstring():
    assert monotonic([4, 1, 0, -10]) is True


# R1 — Casos crescentes e decrescentes


def test_r1_lista_estritamente_crescente():
    assert monotonic([1, 2, 3, 4, 5]) is True


def test_r1_lista_estritamente_decrescente():
    assert monotonic([5, 4, 3, 2, 1]) is True


def test_r1_lista_crescente_com_elementos_repetidos():
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_lista_decrescente_com_elementos_repetidos():
    assert monotonic([3, 3, 2, 2, 1]) is True


def test_r1_todos_elementos_iguais():
    assert monotonic([7, 7, 7, 7]) is True


# R1 — Casos não monotônicos => False


def test_r1_sobe_e_desce_no_meio():
    assert monotonic([1, 3, 2]) is False


def test_r1_desce_e_sobe_no_meio():
    assert monotonic([3, 1, 2]) is False


def test_r1_oscilacao_repetida():
    assert monotonic([1, 2, 1, 2, 1]) is False


def test_r1_pico_no_fim_nao_monotonico():
    assert monotonic([1, 2, 3, 2]) is False


# R1 — Valores-limite (lista vazia e com um elemento)


def test_r1_lista_vazia_e_monotonica():
    assert monotonic([]) is True


def test_r1_lista_com_um_elemento_e_monotonica():
    assert monotonic([42]) is True


def test_r1_lista_com_dois_elementos_crescente():
    assert monotonic([1, 2]) is True


def test_r1_lista_com_dois_elementos_decrescente():
    assert monotonic([2, 1]) is True


# R1 — Números negativos e de ponto flutuante


def test_r1_negativos_crescentes():
    assert monotonic([-10, -5, 0, 5]) is True


def test_r1_negativos_decrescentes():
    assert monotonic([5, 0, -5, -10]) is True


def test_r1_floats_crescentes():
    assert monotonic([0.1, 0.5, 1.25, 3.0]) is True


def test_r1_floats_nao_monotonicos():
    assert monotonic([0.1, 0.5, 0.2]) is False


# R1 — Diferença mínima em fronteira de igualdade


def test_r1_quase_crescente_com_um_decrescimo_minimo():
    assert monotonic([1, 2, 3, 3.0000001, 2.9999999]) is False
