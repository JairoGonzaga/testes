import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 — Retorna True se um dos números for igual à soma dos outros dois
#      e todos os números forem inteiros. Caso contrário, retorna False.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_soma_no_terceiro_argumento():
    # any_int(5, 2, 7) ➞ True  (7 == 5 + 2)
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_nenhum_numero_e_soma_dos_outros():
    # any_int(3, 2, 2) ➞ False  (nenhum é soma dos outros dois)
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_com_negativo():
    # any_int(3, -2, 1) ➞ True  (3 == -2 + 1 -> -1? não; 1 == 3 + -2 -> 1 ✔)
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_com_float_nao_inteiro():
    # any_int(3.6, -2.2, 2) ➞ False  (3.6 não é inteiro)
    assert any_int(3.6, -2.2, 2) is False


# Verificação de cada posição como "soma dos outros dois"
def test_r1_primeiro_argumento_e_soma_dos_outros():
    # x = y + z
    assert any_int(5, 2, 3) is True


def test_r1_segundo_argumento_e_soma_dos_outros():
    # y = x + z
    assert any_int(2, 5, 3) is True


def test_r1_terceiro_argumento_e_soma_dos_outros():
    # z = x + y
    assert any_int(2, 3, 5) is True


# Nenhum número é soma dos outros dois -> False
def test_r1_nenhum_numero_e_soma_retorna_false():
    assert any_int(1, 2, 4) is False


# Todos iguais a zero: 0 == 0 + 0 -> True (inteiros)
def test_r1_zeros_sao_inteiros_e_satisfazem_a_regra():
    assert any_int(0, 0, 0) is True


# Valores-limite com negativos
def test_r1_soma_com_dois_negativos_resultando_em_negativo():
    # -5 == -2 + -3
    assert any_int(-5, -2, -3) is True


def test_r1_soma_envolvendo_zero():
    # 4 == 4 + 0
    assert any_int(4, 4, 0) is True


# Entradas não inteiras: mesmo que a igualdade de soma valha, deve ser False
def test_r1_float_com_valor_inteiro_ainda_e_considerado_inteiro_ou_nao():
    # Caso de fronteira: 2.0 é numericamente inteiro, mas o tipo é float.
    # Segundo a regra "all numbers are integers", tipo float não é inteiro.
    assert any_int(2.0, 1, 1) is False


def test_r1_float_nao_inteiro_mesmo_com_igualdade_de_soma():
    # 2.5 == 1.5 + 1, porém 2.5 não é inteiro
    assert any_int(2.5, 1.5, 1) is False


def test_r1_string_nao_e_inteiro_retorna_false():
    assert any_int("5", 2, 3) is False


def test_r1_none_nao_e_inteiro_retorna_false():
    assert any_int(None, 2, 3) is False


# Booleanos: bool é subclasse de int em Python, mas não deve ser tratado
# como inteiro válido no contexto da regra.
def test_r1_booleano_nao_e_considerado_inteiro():
    assert any_int(True, 0, 1) is False
