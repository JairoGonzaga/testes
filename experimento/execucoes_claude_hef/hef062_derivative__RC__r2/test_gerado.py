import pytest

from alvo import derivative


# R1 - Derivada de polinômio: retorna [i * xs[i] for i >= 1]

def test_r1_exemplo_docstring_primeiro():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_segundo():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_constante_resulta_em_lista_vazia():
    assert derivative([7]) == []


def test_r1_lista_vazia_resulta_em_lista_vazia():
    assert derivative([]) == []


def test_r1_dois_coeficientes_resulta_em_um_elemento():
    assert derivative([5, 3]) == [3]


def test_r1_termo_constante_nao_aparece_no_resultado():
    # xs[0] é descartado, independentemente do seu valor
    assert derivative([100, 2, 3]) == [2, 6]
    assert derivative([-50, 2, 3]) == [2, 6]


def test_r1_primeiro_coeficiente_zero_nao_afeta_demais():
    assert derivative([0, 1, 2]) == [1, 4]


def test_r1_coeficientes_zero_geram_zero_no_resultado():
    assert derivative([1, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficiente_linear_com_potencia_um():
    # i = 1 -> fator 1
    assert derivative([0, 7]) == [7]


def test_r1_potencias_altas():
    # i = 4 -> fator 4, i = 5 -> fator 5
    assert derivative([0, 0, 0, 0, 1, 1]) == [0, 0, 0, 4, 5]


def test_r1_coeficientes_negativos():
    assert derivative([0, -1, -2, -3]) == [-1, -4, -9]


def test_r1_coeficientes_decimais():
    assert derivative([1.5, 2.0, 0.5]) == [2.0, 1.0]


def test_r1_tamanho_do_resultado_e_tamanho_da_entrada_menos_um():
    for n in range(1, 10):
        xs = list(range(1, n + 1))
        assert len(derivative(xs)) == n - 1 if n > 0 else True


def test_r1_resultado_nao_modifica_entrada():
    xs = [3, 1, 2, 4, 5]
    original = list(xs)
    derivative(xs)
    assert xs == original


def test_r1_retorna_lista():
    assert isinstance(derivative([1, 2, 3]), list)
    assert isinstance(derivative([]), list)
    assert isinstance(derivative([1]), list)


def test_r1_tupla_de_entrada_retorna_lista():
    # enumerate funciona sobre tuplas; o slice [1:] também
    assert derivative((3, 1, 2)) == [1, 4]


def test_r1_entrada_nao_numerica_propaga_erro_de_tipo():
    # i * x com x string: int * str gera repetição, então testamos
    # apenas que o comportamento atual não é silenciosamente alterado
    assert derivative([0, "a"]) == ["a"]
