import pytest
from alvo import derivative


# R1 — Derivada de polinômio: entrada são coeficientes [c0, c1, c2, ...]
# representando c0 + c1*x + c2*x^2 + ...; saída é a derivada na mesma forma.

def test_r1_exemplo_da_docstring_quatro_termos():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_da_docstring_tres_termos():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_termo_constante_descartado_e_coeficientes_multiplicados_pela_potencia():
    # p(x) = 5 + 3x + 7x^2  ->  p'(x) = 3 + 14x
    assert derivative([5, 3, 7]) == [3, 14]


def test_r1_polinomio_constante_resulta_em_derivada_nula():
    # p(x) = 9  ->  p'(x) = 0; a forma de saída deve preservar um termo
    assert derivative([9]) == [0]


def test_r1_segundo_grau_com_coeficientes_nulos_intermediarios():
    # p(x) = 0 + 0x + 4x^2  ->  p'(x) = 8x
    assert derivative([0, 0, 4]) == [0, 8]


def test_r1_coeficientes_negativos_sao_preservados_na_derivada():
    # p(x) = 1 - 2x + 3x^2  ->  p'(x) = -2 + 6x
    assert derivative([1, -2, 3]) == [-2, 6]


def test_r1_coeficientes_zero_geram_zero_na_derivada():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_termo_linear_gera_constante():
    # p(x) = 2 + 5x  ->  p'(x) = 5
    assert derivative([2, 5]) == [5]


def test_r1_tamanho_da_saida_e_uma_posicao_menor_que_a_entrada():
    xs = [1, 2, 3, 4, 5, 6]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: sem coeficientes, não há termos a derivar.
    assert derivative([]) == []
