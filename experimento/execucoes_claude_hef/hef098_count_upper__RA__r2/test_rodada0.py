import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (A, E, I, O, U) apenas em índices pares.

# Exemplos da docstring
def test_r1_docstring_exemplo_aBCdEf_retorna_1():
    assert count_upper('aBCdEf') == 1


def test_r1_docstring_exemplo_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_docstring_exemplo_dBBE_retorna_0():
    assert count_upper('dBBE') == 0


# Entrada vazia
def test_r1_string_vazia_retorna_0():
    assert count_upper('') == 0


# Um único caractere (laço executa uma vez, índice 0 é par)
def test_r1_um_caractere_vogal_maiuscula_no_indice_0_retorna_1():
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_minuscula_retorna_0():
    assert count_upper('a') == 0


def test_r1_um_caractere_consoante_maiuscula_retorna_0():
    assert count_upper('B') == 0


# Dois caracteres (índice 1 é ímpar e não deve contar)
def test_r1_vogal_maiuscula_no_indice_1_nao_conta():
    assert count_upper('BA') == 0


def test_r1_vogais_maiusculas_nos_indices_0_e_1_conta_so_indice_0():
    assert count_upper('AE') == 1


# Todas as vogais maiúsculas nos índices pares
def test_r1_todas_vogais_maiusculas_em_indices_pares_conta_todas():
    assert count_upper('AxExIxOxU') == 5


def test_r1_vogais_maiusculas_em_todos_indices_conta_apenas_pares():
    # índices: 0=A(par), 1=E(ímpar), 2=I(par), 3=O(ímpar), 4=U(par)
    assert count_upper('AEIOU') == 3


# Vogais maiúsculas em índices ímpares não contam
def test_r1_vogais_maiusculas_somente_em_indices_impares_retorna_0():
    assert count_upper('xAxExIx') == 0


# Vogais minúsculas nunca contam, mesmo em índices pares
def test_r1_vogais_minusculas_em_indices_pares_retorna_0():
    assert count_upper('aeiou') == 0


def test_r1_vogais_minusculas_misturadas_com_maiusculas_contam_so_maiusculas():
    # índices pares: 0=a, 2=E, 4=i, 6=O -> só E e O são maiúsculas
    assert count_upper('aBEdiFO') == 2


# Consoantes maiúsculas não contam
def test_r1_consoantes_maiusculas_em_indices_pares_retorna_0():
    assert count_upper('BCDFGHJ') == 0


# Caracteres não alfabéticos em índices pares não contam
def test_r1_digitos_e_simbolos_em_indices_pares_retornam_0():
    assert count_upper('1 3!5') == 0


def test_r1_espaco_em_indice_par_nao_conta():
    assert count_upper(' A ') == 0


# Comprimento par e ímpar
def test_r1_comprimento_par_com_vogal_no_ultimo_indice_par():
    # índices pares: 0,2 -> 'A','x'; índice 1='x', 3='E' ímpar
    assert count_upper('AxxE') == 1


def test_r1_comprimento_impar_com_vogal_no_ultimo_indice_par():
    # 'xxO' -> índice 2 é par e contém 'O'
    assert count_upper('xxO') == 1


# Vogal maiúscula acentuada não está em "AEIOU"
def test_r1_vogal_maiuscula_acentuada_nao_conta():
    assert count_upper('Á') == 0
    assert count_upper('ÉxÍ') == 0


# Sequência longa com mistura, para exercitar várias iterações do laço
def test_r1_string_longa_mista_conta_corretamente():
    s = 'AbEcIdOfUgAhEiOjUk'
    # índices pares: 0=A,2=E,4=I,6=O,8=U,10=A,12=E,14=O,16=U -> maiúsculas AEIOU: A,E,I,O,U,A,E,O,U
    # verificação manual: posições pares contêm A,E,I,O,U,A,E,O,U? Confirmar pelo código atual:
    assert count_upper(s) == sum(1 for i in range(0, len(s), 2) if s[i] in "AEIOU")


# Entradas inválidas: o código não as trata explicitamente
def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(123)
