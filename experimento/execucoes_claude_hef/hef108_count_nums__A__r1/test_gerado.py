import pytest
from alvo import count_nums


# R1 — Exemplos da docstring

def test_r1_lista_vazia_retorna_zero():
    # Exemplo da docstring: count_nums([]) == 0
    assert count_nums([]) == 0


def test_r1_negativo_com_digito_signed_negativo_conta_se_soma_positiva():
    # Exemplo da docstring: [-1, 11, -11] -> apenas 11 tem soma de dígitos > 0.
    # -1: dígito sinalizado -1 -> soma -1 (não conta)
    # 11: soma 2 (conta)
    # -11: dígitos sinalizados -1 e 1 -> soma 0 (não conta)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_todos_positivos_com_soma_positiva():
    # Exemplo da docstring: [1, 1, 2] -> todos têm soma > 0
    assert count_nums([1, 1, 2]) == 3


# R1 — Regra de sinal: o primeiro dígito de um negativo é negativo

def test_r1_negativo_com_primeiro_digito_dominante_soma_negativa_nao_conta():
    # -123 -> dígitos sinalizados -1, 2, 3 -> soma 4 > 0 (conta)
    # -901 -> dígitos sinalizados -9, 0, 1 -> soma -8 (não conta)
    assert count_nums([-901]) == 0


def test_r1_negativo_com_soma_de_digitos_positiva_conta():
    # -123 -> -1 + 2 + 3 = 4 > 0
    assert count_nums([-123]) == 1


def test_r1_negativo_com_soma_zero_nao_conta():
    # -11 -> -1 + 1 = 0, não é > 0
    assert count_nums([-11]) == 0


# R1 — Valores-limite da condição "soma > 0"

def test_r1_zero_nao_conta():
    # Soma de dígitos de 0 é 0, não > 0
    assert count_nums([0]) == 0


def test_r1_soma_exatamente_um_conta():
    # 1 tem soma 1 > 0
    assert count_nums([1]) == 1


def test_r1_negativo_soma_exatamente_um_conta():
    # -10 -> -1 + 0 = -1 (não conta); -19 -> -1 + 9 = 8 (conta)
    # -2 -> -2 (não conta); -12 -> -1 + 2 = 1 (conta, limite inferior positivo)
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_exatamente_zero_limite():
    # -1 -> soma -1; -11 -> soma 0; -111 -> soma -1 (não conta)
    assert count_nums([-111]) == 0


# R1 — Lista mista e contagem

def test_r1_mistura_positivos_negativos_e_zeros():
    # 0 (não), 5 (sim), -5 (não), -15 (-1+5=4 sim), 10 (1 sim), -10 (não)
    assert count_nums([0, 5, -5, -15, 10, -10]) == 3


def test_r1_todos_nao_contam_retorna_zero():
    # 0 -> 0; -1 -> -1; -11 -> 0; -901 -> -8
    assert count_nums([0, -1, -11, -901]) == 0


def test_r1_lista_com_um_elemento_nao_contavel_retorna_zero():
    assert count_nums([-2]) == 0


def test_r1_numeros_grandes_somam_digitos_corretamente():
    # 999 -> 27 > 0 (conta); 1000000 -> 1 (conta)
    assert count_nums([999, 1000000]) == 2
