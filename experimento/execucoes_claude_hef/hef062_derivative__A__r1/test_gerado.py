import pytest
from alvo import derivative


# R1 — Derivada de polinômio: xs[0] + xs[1]*x + xs[2]*x^2 + ...
# Resultado no mesmo formato: coeficientes da derivada, onde o novo coeficiente
# de índice i é (i+1) * xs[i+1].

def test_r1_exemplo_da_docstring_quatro_graus():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_da_docstring_dois_graus():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_termo_constante_e_descartado():
    # A constante xs[0] não contribui para a derivada.
    assert derivative([7, 3]) == [3]


def test_r1_polinomio_linear_resulta_em_constante():
    # Derivada de a0 + a1*x é a1.
    assert derivative([5, 9]) == [9]


def test_r1_coeficientes_zero_geram_zero():
    assert derivative([0, 0, 0]) == [0, 0]


def test_r1_coeficientes_negativos_sao_tratados():
    # 2*x com coeficiente negativo: derivada de -1 + (-2)x + (-3)x^2 -> [-2, -6]
    assert derivative([-1, -2, -3]) == [-2, -6]


def test_r1_multiplicador_e_o_indice_mais_um():
    # xs[i] * x^i derivado = i * xs[i] * x^(i-1); coef. de x^(i-1) = i * xs[i]
    # Para xs = [0, 0, 0, 1] (x^3), derivada = 3x^2 -> [0, 0, 3]
    assert derivative([0, 0, 0, 1]) == [0, 0, 3]


# R1 — Fronteiras de tamanho da lista

def test_r1_lista_com_um_elemento_resulta_em_lista_vazia():
    # Polinômio constante: derivada é zero, representada sem coeficientes.
    assert derivative([4]) == []


def test_r1_lista_vazia_resulta_em_lista_vazia():
    assert derivative([]) == []


def test_r1_lista_com_dois_elementos_limite_minimo_nao_vazio():
    assert derivative([0, 1]) == [1]


# R1 — Forma do resultado

def test_r1_resultado_tem_tamanho_uma_posicao_menor_que_a_entrada():
    xs = [3, 1, 2, 4, 5]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_resultado_e_uma_lista():
    assert isinstance(derivative([3, 1, 2]), list)
