import pytest
from alvo import derivative


# R1 — Derivada do polinômio na mesma forma (lista de coeficientes)
# xs[0] + xs[1]*x + xs[2]*x^2 + ... -> derivada: xs[1] + 2*xs[2]*x + 3*xs[3]*x^2 + ...

def test_r1_exemplo_da_docstring_cinco_coeficientes():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_da_docstring_tres_coeficientes():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_resultado_tem_um_coeficiente_a_menos():
    xs = [7, 8, 9, 10]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_termo_constante_desaparece():
    # A derivada de uma constante é zero; o termo constante não aparece no resultado.
    assert derivative([5, 0, 0]) == [0, 0]


def test_r1_polinomio_linear():
    # p(x) = 4 + 3x -> p'(x) = 3
    assert derivative([4, 3]) == [3]


def test_r1_coeficientes_zero_sao_preservados_como_zero():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficientes_negativos():
    # p(x) = 1 - 2x + 3x^2 -> p'(x) = -2 + 6x
    assert derivative([1, -2, 3]) == [-2, 6]


def test_r1_potencias_multiplicam_coeficientes_corretamente():
    # p(x) = x^3 -> xs = [0, 0, 0, 1] -> p'(x) = 3x^2 -> [0, 0, 3]
    assert derivative([0, 0, 0, 1]) == [0, 0, 3]


# R1 — Valores-limite de tamanho da entrada

def test_r1_limite_lista_com_um_coeficiente_resulta_em_lista_vazia():
    # Polinômio constante: derivada é zero, representado por lista vazia
    assert derivative([10]) == []


def test_r1_limite_lista_vazia():
    assert derivative([]) == []


def test_r1_limite_dois_coeficientes():
    # p(x) = a + bx -> p'(x) = b
    assert derivative([2, 5]) == [5]
