"""Testes de regressão para derivative (fixam o comportamento atual)."""

import pytest

from alvo import derivative


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_polinomio_grau_4():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_polinomio_grau_2():
    assert derivative([1, 2, 3]) == [2, 6]


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite da comprehension/slice
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    # enumerate([]) -> [] ; [][1:] -> []
    assert derivative([]) == []


def test_r1_um_elemento_retorna_lista_vazia():
    # Apenas termo constante: derivada é zero e é descartada pelo slice [1:]
    assert derivative([7]) == []


def test_r1_dois_elementos_retorna_um_elemento():
    assert derivative([5, 3]) == [3]


def test_r1_termo_constante_nao_aparece_no_resultado():
    # xs[0] é descartado independentemente do seu valor
    assert derivative([100, 2, 3]) == [2, 6]
    assert derivative([-100, 2, 3]) == [2, 6]


def test_r1_todos_coeficientes_zero():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficientes_nulos_intermediarios():
    assert derivative([1, 0, 0, 4]) == [0, 0, 12]


def test_r1_apenas_coeficiente_linear():
    # xs = [c0, c1] -> derivada = [c1]
    assert derivative([0, 9]) == [9]


def test_r1_coeficientes_negativos():
    assert derivative([0, -1, -2, -3]) == [-1, -4, -9]


def test_r1_mistura_de_sinais():
    assert derivative([2, -3, 4, -5]) == [-3, 8, -15]


def test_r1_valores_grandes():
    assert derivative([0, 10**6, 10**6]) == [10**6, 2 * 10**6]


def test_r1_coeficientes_floats():
    assert derivative([1.5, 2.0, 3.0]) == [2.0, 6.0]


def test_r1_tamanho_do_resultado_e_len_menos_um():
    xs = [1, 2, 3, 4, 5, 6]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_resultado_e_lista():
    assert isinstance(derivative([1, 2, 3]), list)


def test_r1_nao_modifica_lista_de_entrada():
    xs = [3, 1, 2, 4, 5]
    copia = list(xs)
    derivative(xs)
    assert xs == copia


def test_r1_multiplicacao_pelo_indice_correta_em_cada_posicao():
    # i * x para i = 1..n-1
    xs = [0, 1, 1, 1, 1]
    assert derivative(xs) == [1, 2, 3, 4]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: o código não valida)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(5)


def test_r1_entrada_string_gera_erro_na_multiplicacao():
    # enumerate funciona em str, mas i * "a" produz string repetida;
    # o comportamento atual devolve lista de strings sem erro.
    assert derivative("abc") == ["", "a" * 2][:0] + [1 * "b", 2 * "c"]


def test_r1_elementos_nao_numericos_em_lista_levantam_erro():
    with pytest.raises(TypeError):
        derivative([1, "x", 3])
