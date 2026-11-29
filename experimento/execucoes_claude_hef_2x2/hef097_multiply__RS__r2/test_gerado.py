import pytest
from alvo import multiply


# ---------------------------------------------------------------------------
# R1 - Produto dos algarismos das unidades (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_menos15_retorna_20():
    assert multiply(14, -15) == 20


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite do código atual:
#      abs(a % 10) * abs(b % 10)
# ---------------------------------------------------------------------------

def test_r1_zero_e_zero_retorna_0():
    assert multiply(0, 0) == 0


def test_r1_zero_com_valor_nao_nulo_retorna_0():
    assert multiply(0, 7) == 0
    assert multiply(7, 0) == 0


def test_r1_limite_unidade_9_com_9_retorna_81():
    assert multiply(9, 9) == 81


def test_r1_limite_unidade_1_com_1_retorna_1():
    assert multiply(1, 1) == 1


def test_r1_multiplos_de_10_retornam_0():
    assert multiply(10, 20) == 0
    assert multiply(100, 1000) == 0


def test_r1_ambos_negativos_usam_modulo_do_algarismo():
    # Python: -13 % 10 == 7, -27 % 10 == 3 -> 7 * 3 == 21
    assert multiply(-13, -27) == 21


def test_r1_apenas_a_negativo():
    # -13 % 10 == 7; 25 % 10 == 5 -> 35
    assert multiply(-13, 25) == 35


def test_r1_apenas_b_negativo():
    # 13 % 10 == 3; -25 % 10 == 5 -> 15
    assert multiply(13, -25) == 15


def test_r1_negativo_multiplo_de_10_retorna_0():
    assert multiply(-20, 15) == 0
    assert multiply(-20, -30) == 0


def test_r1_resultado_nao_depende_da_dezena():
    assert multiply(123, 456) == multiply(3, 6) == 18


def test_r1_valores_grandes_usam_apenas_unidade():
    assert multiply(999999, 888888) == 72


def test_r1_resultado_sempre_nao_negativo():
    assert multiply(-1, 1) == 1
    assert multiply(-3, -7) == 21
    assert multiply(-9, 9) == 81


def test_r1_unidades_iguais_zero_com_negativo_multiplo():
    assert multiply(-10, -10) == 0


# ---------------------------------------------------------------------------
# Entradas inválidas: a regra diz "Assume the input is always valid",
# mas o comportamento atual com tipos não inteiros é fixado abaixo.
# ---------------------------------------------------------------------------

def test_r1_float_levanta_typeerror_no_modulo_nao_ocorre_mas_resultado_e_float():
    # 14.5 % 10 == 4.5 e 2.0 % 10 == 2.0 -> 9.0 (comportamento atual)
    assert multiply(14.5, 2.0) == 9.0


def test_r1_string_levanta_typeerror():
    with pytest.raises(TypeError):
        multiply("148", 412)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        multiply(None, 2)
