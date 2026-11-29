"""Testes de regressão para derivative (HumanEval/62 / HumanEvalFix).

Fixam o comportamento atual de:
    return [(i * x) for i, x in enumerate(xs)][1:]
"""

import pytest

from alvo import derivative


# R1 - Exemplos da docstring


def test_r1_exemplo_docstring_grau_4():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_grau_2():
    assert derivative([1, 2, 3]) == [2, 6]


# R1 - Caminhos e valores-limite do laço / slice


def test_r1_lista_vazia_retorna_vazia():
    assert derivative([]) == []


def test_r1_um_elemento_retorna_vazia():
    # enumerate produz 1 item; [1:] remove-o
    assert derivative([7]) == []


def test_r1_dois_elementos_limite_minimo_nao_vazio():
    # menor entrada que produz saída não vazia
    assert derivative([5, 3]) == [3]


def test_r1_constante_zero_derivada_zero():
    assert derivative([0]) == []
    assert derivative([0, 0, 0]) == [0, 0]


def test_r1_descarta_termo_constante_xs0_nao_influencia():
    # xs[0] é multiplicado por 0 e descartado pelo slice
    assert derivative([100, 1]) == [1]
    assert derivative([-100, 1]) == [1]


def test_r1_saida_tem_len_menos_um():
    xs = [1, 2, 3, 4, 5, 6]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_saida_tem_len_menos_um_para_lista_de_dois():
    assert len(derivative([9, 9])) == 1


# R1 - Valores de coeficientes (sinal, zero, grandes, não inteiros)


def test_r1_coeficientes_negativos():
    assert derivative([0, -1, -2, -3]) == [-1, -4, -9]


def test_r1_coeficientes_mistos_sinal():
    assert derivative([2, -3, 4, -5]) == [-3, 8, -15]


def test_r1_coeficientes_zero_intermediarios():
    assert derivative([1, 0, 0, 4]) == [0, 0, 12]


def test_r1_coeficiente_zero_no_inicio_da_derivada():
    assert derivative([5, 0, 2]) == [0, 4]


def test_r1_coeficientes_grandes_inteiros():
    assert derivative([0, 10**6, 10**6]) == [10**6, 2 * 10**6]


def test_r1_coeficientes_float():
    assert derivative([1.5, 2.0, 3.0]) == [2.0, 6.0]


def test_r1_coeficientes_float_resultado_fracionario():
    assert derivative([0, 0.5, 0.25]) == [0.5, 0.5]


def test_r1_tipo_de_saida_e_lista():
    assert isinstance(derivative([1, 2, 3]), list)


def test_r1_nao_modifica_entrada():
    xs = [3, 1, 2, 4, 5]
    original = list(xs)
    derivative(xs)
    assert xs == original


def test_r1_nao_modifica_entrada_lista_vazia():
    xs = []
    derivative(xs)
    assert xs == []


def test_r1_retorno_independente_da_entrada():
    xs = [1, 2, 3]
    resultado = derivative(xs)
    assert resultado is not xs


# R1 - Entradas inválidas (comportamento atual do código)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(5)




def test_r1_entrada_tupla_retorna_lista():
    assert derivative((1, 2, 3)) == [2, 6]
    assert isinstance(derivative((1, 2, 3)), list)


def test_r1_entrada_com_none_no_meio_levanta_type_error():
    with pytest.raises(TypeError):
        derivative([1, None, 3])
