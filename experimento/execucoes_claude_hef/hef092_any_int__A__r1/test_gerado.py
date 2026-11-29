import pytest
from alvo import any_int


# R1 — Retorna True se um dos números for igual à soma dos outros dois
#      e todos os números forem inteiros; caso contrário, retorna False.


# ---------- R1: casos verdadeiros (exemplos da docstring) ----------

def test_r1_exemplo_5_2_7_retorna_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_3_menos2_1_retorna_true():
    assert any_int(3, -2, 1) is True


# ---------- R1: casos falsos (exemplos da docstring) ----------

def test_r1_exemplo_3_2_2_retorna_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_decimais_retorna_false():
    assert any_int(3.6, -2.2, 2) is False


# ---------- R1: qualquer posição pode ser a soma ----------

def test_r1_soma_na_primeira_posicao_retorna_true():
    # x = y + z
    assert any_int(5, 2, 3) is True


def test_r1_soma_na_segunda_posicao_retorna_true():
    # y = x + z
    assert any_int(2, 5, 3) is True


def test_r1_soma_na_terceira_posicao_retorna_true():
    # z = x + y
    assert any_int(2, 3, 5) is True


# ---------- R1: nenhum número é soma dos outros dois ----------

def test_r1_nenhum_numero_e_soma_retorna_false():
    assert any_int(1, 2, 4) is False


# ---------- R1: valores-limite e casos com zero ----------

def test_r1_zeros_retornam_true():
    # 0 = 0 + 0
    assert any_int(0, 0, 0) is True


def test_r1_zero_como_soma_de_inteiros_opostos_retorna_true():
    # 0 = 5 + (-5)
    assert any_int(0, 5, -5) is True


def test_r1_numero_igual_a_soma_com_zero_retorna_true():
    # 4 = 4 + 0
    assert any_int(4, 4, 0) is True


def test_r1_negativos_com_soma_valida_retornam_true():
    # -3 = -1 + (-2)
    assert any_int(-3, -1, -2) is True


def test_r1_negativos_sem_soma_valida_retornam_false():
    assert any_int(-1, -2, -4) is False


# ---------- R1: entradas não inteiras devem retornar False ----------

def test_r1_float_inteiro_mas_tipo_float_retorna_false():
    # Valores numericamente inteiros, porém do tipo float: "all numbers are integers"
    # é verificado pela regra; aqui o tipo float é considerado não inteiro.
    assert any_int(5.0, 2, 3) is False


def test_r1_um_decimal_nao_inteiro_retorna_false():
    # 2.5 + 2.5 = 5, mas 2.5 não é inteiro
    assert any_int(5, 2.5, 2.5) is False


def test_r1_string_nao_inteira_retorna_false():
    assert any_int("5", 2, 3) is False


def test_r1_none_retorna_false():
    assert any_int(None, 2, 3) is False


# ---------- R1: parametrizado para cobertura adicional ----------

@pytest.mark.parametrize(
    "x, y, z, esperado",
    [
        (1, 1, 2, True),    # z = x + y
        (10, 20, 30, True),  # z = x + y
        (7, 7, 14, True),   # z = x + y
        (1, 2, 3, True),    # z = x + y
        (1, 2, 5, False),   # nenhuma é soma
        (9, 9, 9, False),   # nenhuma é soma
        (2.1, 2, 4.1, False),  # não inteiros
    ],
)
def test_r1_parametrizado_casos_diversos(x, y, z, esperado):
    assert any_int(x, y, z) is esperado
