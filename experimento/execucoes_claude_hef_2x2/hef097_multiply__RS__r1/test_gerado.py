"""Testes de regressão para multiply.

Fixam o comportamento atual: retorna o produto dos dígitos das unidades
de a e b, usando valor absoluto do resto por 10.
"""
import pytest

from alvo import multiply


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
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
# R1 — Caminhos e valores-limite do código (abs(a % 10) * abs(b % 10))
# ---------------------------------------------------------------------------

def test_r1_ambos_zero_retorna_zero():
    assert multiply(0, 0) == 0


def test_r1_a_zero_retorna_zero():
    assert multiply(0, 7) == 0


def test_r1_b_zero_retorna_zero():
    assert multiply(7, 0) == 0


def test_r1_unidade_zero_com_dezena_nao_zero_retorna_zero():
    # a % 10 == 0 mesmo com a != 0
    assert multiply(10, 9) == 0


def test_r1_unidade_zero_em_b_retorna_zero():
    assert multiply(9, 100) == 0


def test_r1_unidade_nove_limite_superior_retorna_81():
    # maior resto possível por 10 é 9
    assert multiply(9, 9) == 81


def test_r1_limite_superior_nove_com_dez_retorna_zero():
    assert multiply(19, 19) == 81


def test_r1_unidade_um_identidade():
    assert multiply(1, 1) == 1


def test_r1_unidade_um_com_nove():
    assert multiply(11, 9) == 9


def test_r1_unidade_dois_com_cinco():
    assert multiply(2, 5) == 10


def test_r1_unidade_um_com_negativo_usa_valor_absoluto():
    # -1 % 10 == 9 em Python; abs(9) == 9
    assert multiply(1, -1) == 9


def test_r1_ambos_negativos_produto_positivo():
    assert multiply(-3, -4) == 12


def test_r1_a_negativo_b_positivo():
    assert multiply(-3, 4) == 12


def test_r1_a_positivo_b_negativo():
    assert multiply(3, -4) == 12


def test_r1_negativo_multiplo_de_dez_retorna_zero():
    # -20 % 10 == 0
    assert multiply(-20, 5) == 0


def test_r1_negativo_com_unidade_nove_em_a():
    # -19 % 10 == 1 em Python
    assert multiply(-19, 2) == 2


def test_r1_negativo_com_unidade_cinco_em_b():
    # -5 % 10 == 5
    assert multiply(3, -5) == 15


def test_r1_so_unidades_importam_nao_dezenas():
    assert multiply(123, 456) == 18  # 3 * 6


def test_r1_centenas_nao_afetam_resultado():
    assert multiply(1000, 1) == 0
    assert multiply(999, 9) == 81


def test_r1_inteiros_grandes_usam_apenas_unidade():
    assert multiply(123456789, 987654321) == 9


def test_r1_resultado_sempre_entre_zero_e_oitenta_e_um_para_valores_comuns():
    for a in range(-20, 21):
        for b in range(-20, 21):
            r = multiply(a, b)
            assert 0 <= r <= 81


# ---------------------------------------------------------------------------
# R1 — Entradas válidas de tipos inteiros especiais
# ---------------------------------------------------------------------------

def test_r1_aceita_bool_como_inteiro():
    # bool é subclasse de int; comportamento atual aceita
    assert multiply(True, True) == 1
    assert multiply(False, 5) == 0
