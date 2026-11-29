import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (A, E, I, O, U) em índices pares (0-based).

def test_r1_exemplo_aBCdEf_retorna_1():
    # 'E' está no índice 4 (par) e é vogal maiúscula; 'B' e 'C' não são vogais.
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_abcdefg_retorna_0():
    # Nenhuma letra maiúscula presente.
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_dBBE_retorna_0():
    # 'E' está no índice 3 (ímpar), portanto não conta.
    assert count_upper('dBBE') == 0


def test_r1_string_vazia_retorna_0():
    # Fronteira: sem caracteres, não há índices pares com vogais.
    assert count_upper('') == 0


def test_r1_um_caractere_vogal_maiuscula_indice_0_retorna_1():
    # Fronteira: índice 0 é par e a vogal maiúscula está nele.
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_minuscula_retorna_0():
    # Fronteira: vogal minúscula não conta.
    assert count_upper('a') == 0


def test_r1_um_caractere_consoante_maiuscula_retorna_0():
    assert count_upper('B') == 0


def test_r1_vogal_maiuscula_em_indice_impar_nao_conta():
    # 'A' no índice 1 (ímpar) não conta.
    assert count_upper('bA') == 0


def test_r1_todas_vogais_maiusculas_em_indices_pares():
    # Índices 0, 2, 4, 6, 8 são pares: A(0), E(2), I(4), O(6), U(8).
    assert count_upper('AbEdIfOhU') == 5


def test_r1_vogais_maiusculas_apenas_em_indices_impares():
    # Todas as vogais maiúsculas estão em índices ímpares: E(1), I(3), O(5).
    assert count_upper('xEyIzO') == 0


def test_r1_consoantes_maiusculas_em_indices_pares_nao_contam():
    assert count_upper('BCDFG') == 0


def test_r1_mistura_vogais_maiusculas_pares_e_impares():
    # Índices: 0 'A'(par, conta), 1 'E'(ímpar), 2 'I'(par, conta), 3 'O'(ímpar).
    assert count_upper('AEIO') == 2


def test_r1_maiuscula_em_indice_zero_que_nao_e_vogal_nao_conta():
    assert count_upper('Xa') == 0
