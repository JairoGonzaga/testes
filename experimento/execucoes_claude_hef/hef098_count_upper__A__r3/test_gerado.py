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


def test_r1_um_caractere_vogal_maiuscula_no_indice_0_conta():
    # Fronteira: índice 0 é par.
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_maiuscula_fora_de_indice_par_nao_conta():
    # Fronteira: string de um caractere cujo único índice é 0; consoante não conta.
    assert count_upper('B') == 0


def test_r1_vogal_maiuscula_em_indice_impar_nao_conta():
    # Índice 1 é ímpar.
    assert count_upper('EA') == 1  # 'E' (índice 0) conta; 'A' (índice 1) não.


def test_r1_todas_vogais_maiusculas_em_indices_pares():
    # Índices 0, 2, 4, 6, 8 são pares.
    assert count_upper('AxExIxOxU') == 5


def test_r1_todas_vogais_maiusculas_em_indices_impares_retorna_0():
    # Vogais maiúsculas apenas em índices ímpares (1, 3, 5, 7).
    assert count_upper('xAxExIxO') == 0


def test_r1_consoantes_maiusculas_em_indices_pares_nao_contam():
    assert count_upper('BCDFGHJ') == 0


def test_r1_vogais_minusculas_em_indices_pares_nao_contam():
    assert count_upper('aeiouaeiou') == 0


def test_r1_mistura_de_vogais_maiusculas_e_minusculas():
    # Índices pares: 0='A'(conta), 2='e'(não), 4='I'(conta), 6='o'(não) => 2
    assert count_upper('AbeIxoU') == 2
