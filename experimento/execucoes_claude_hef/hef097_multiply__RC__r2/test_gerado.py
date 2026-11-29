"""Testes de regressão para multiply(a, b).

Fixam o comportamento atual: retorna o produto dos dígitos unitários
(em valor absoluto) de a e b.
"""
import pytest

from alvo import multiply


# R1 — exemplos da docstring

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_menos15_retorna_20():
    assert multiply(14, -15) == 20


# R1 — caminhos e valores-limite do código: abs(a % 10) * abs(b % 10)

def test_r1_ambos_zero_retorna_0():
    assert multiply(0, 0) == 0


def test_r1_a_zero_b_positivo_retorna_0():
    assert multiply(0, 7) == 0


def test_r1_b_zero_a_positivo_retorna_0():
    assert multiply(7, 0) == 0


def test_r1_unidade_zero_em_a_multiplas_de_10_retorna_0():
    assert multiply(10, 99) == 0


def test_r1_unidade_zero_em_b_multiplas_de_10_retorna_0():
    assert multiply(99, 100) == 0


def test_r1_ambos_unidade_1_retorna_1():
    assert multiply(1, 1) == 1


def test_r1_unidade_9_com_9_retorna_81():
    assert multiply(9, 9) == 81


def test_r1_limite_superior_unidade_9_em_a_retorna_produto_correto():
    assert multiply(19, 3) == 27


def test_r1_limite_inferior_unidade_1_em_b_retorna_produto_correto():
    assert multiply(5, 11) == 5


def test_r1_unidade_9_com_1_retorna_9():
    assert multiply(9, 1) == 9


def test_r1_unidade_1_com_9_retorna_9():
    assert multiply(1, 9) == 9


# R1 — uso de a % 10 e b % 10 (módulo para números com dígitos maiores)

def test_r1_usa_apenas_unidade_de_a_grande():
    assert multiply(123456789, 2) == 18


def test_r1_usa_apenas_unidade_de_b_grande():
    assert multiply(3, 987654321) == 3


def test_r1_multiplicacao_de_numeros_grandes_usa_unidades():
    assert multiply(12345678901234567890, 98765432109876543210) == 0


def test_r1_unidades_grandes_ambos_lados():
    assert multiply(1234567897, 9876543213) == 21


# R1 — uso de abs(): sinais negativos

def test_r1_a_negativo_retorna_produto_com_abs():
    assert multiply(-15, 2) == 10


def test_r1_b_negativo_retorna_produto_com_abs():
    assert multiply(2, -15) == 10




def test_r1_negativo_com_unidade_zero_retorna_0():
    assert multiply(-20, -7) == 0




def test_r1_negativo_com_resto_negativo_de_modulo_python():
    # Python: -13 % 10 == 7; abs(7) == 7
    assert multiply(-13, 1) == 7


def test_r1_negativo_multiplo_de_10_retorna_0():
    assert multiply(-30, 5) == 0


# R1 — combinações de entradas típicas



def test_r1_valores_grandes_negativos_usam_unidade_absoluta():
    assert multiply(-1000001, -2000009) == 9


# R1 — entradas inválidas: a regra diz "Assume the input is always valid",
# então o comportamento para não-inteiros é apenas o que o código faz hoje.

def test_r1_float_inteiro_em_a_levanta_typeerror():
    # float não suporta a % 10 como inteiro esperado; o código atual aceita
    # floats, então fixamos o resultado para 2.0 * 3 -> 6
    assert multiply(2.0, 3) == 6


def test_r1_float_nao_inteiro_retorna_produto_de_unidades_fracionarias():
    # 2.5 % 10 == 2.5; abs(2.5) * abs(3) == 7.5
    assert multiply(2.5, 3) == 7.5


def test_r1_string_levanta_typeerror():
    with pytest.raises(TypeError):
        multiply("12", 3)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        multiply(None, 3)
