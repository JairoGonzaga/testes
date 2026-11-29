import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (A, E, I, O, U) em índices pares (0-based).

def test_r1_exemplo_aBCdEf_retorna_1():
    # 'aBCdEf': índices pares 0='a',2='C',4='E'; apenas 'E' é vogal maiúscula.
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_abcdefg_retorna_0():
    # Nenhuma vogal maiúscula existe na string.
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_dBBE_retorna_0():
    # 'E' está no índice 3 (ímpar), portanto não é contada.
    assert count_upper('dBBE') == 0


def test_r1_string_vazia_retorna_0():
    # Fronteira: sem caracteres não há índices pares com vogais.
    assert count_upper('') == 0


def test_r1_apenas_vogal_maiuscula_no_indice_0_conta():
    # Fronteira: índice 0 é par e deve ser considerado.
    assert count_upper('A') == 1


def test_r1_vogal_maiuscula_no_indice_1_nao_conta():
    # Fronteira: índice 1 é ímpar e não deve ser considerado.
    assert count_upper('bA') == 0


def test_r1_todas_vogais_maiusculas_em_indices_pares():
    # 'AEIOU' tem vogais maiúsculas nos índices 0,1,2,3,4; pares são 0,2,4 -> 3.
    assert count_upper('AEIOU') == 3


def test_r1_consoantes_maiusculas_nao_contam():
    # Consoantes maiúsculas em índices pares não são vogais.
    assert count_upper('BCDFG') == 0


def test_r1_vogais_minusculas_nao_contam():
    # Apenas vogais MAIÚSCULAS são contadas.
    assert count_upper('aeiou') == 0


def test_r1_mistura_vogais_maiusculas_pares_e_impares():
    # 'UaOiE': índices 0='U'(par, conta), 2='O'(par, conta), 4='E'(par, conta) -> 3.
    assert count_upper('UaOiE') == 3
