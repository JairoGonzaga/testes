import pytest
from alvo import vowels_count


# R1 — Contagem de vogais (a, e, i, o, u), case-insensitive;
#      'y' conta somente quando estiver no final da palavra.

# Exemplos explícitos da docstring
def test_r1_exemplo_abcde_retorna_2():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_acedy_retorna_3():
    assert vowels_count("ACEDY") == 3


# Vogais básicas (minúsculas e maiúsculas)
@pytest.mark.parametrize("word", ["a", "e", "i", "o", "u"])
def test_r1_cada_vogal_minuscula_conta_1(word):
    assert vowels_count(word) == 1


@pytest.mark.parametrize("word", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_conta_1(word):
    assert vowels_count(word) == 1


def test_r1_todas_as_vogais_juntas():
    assert vowels_count("aeiou") == 5


def test_r1_vogais_maiusculas_e_minusculas_misturadas():
    assert vowels_count("AeIoU") == 5


# 'y' no final da palavra conta como vogal
def test_r1_y_no_final_conta_como_vogal():
    assert vowels_count("y") == 1


def test_r1_y_no_final_de_palavra_com_consoantes():
    assert vowels_count("pny") == 1


def test_r1_y_no_final_maiusculo_conta_como_vogal():
    assert vowels_count("Y") == 1


# 'y' fora do final da palavra NÃO conta como vogal
def test_r1_y_no_meio_nao_conta():
    assert vowels_count("pyx") == 0


def test_r1_y_no_inicio_nao_conta():
    assert vowels_count("yes") == 1  # 'e' conta; 'y' inicial não


def test_r1_y_seguido_de_outras_letras_nao_conta():
    assert vowels_count("sky") == 1  # apenas o 'y' final conta


def test_r1_y_no_meio_com_vogais_no_final():
    assert vowels_count("ayb") == 1  # 'a' conta; 'y' no meio não


# Casos sem vogais
def test_r1_string_sem_vogais_retorna_0():
    assert vowels_count("bcdfg") == 0


def test_r1_somente_consoantes_com_y_no_meio_retorna_0():
    assert vowels_count("bcdyfg") == 0


# Fronteiras e entradas especiais
def test_r1_string_vazia_retorna_0():
    assert vowels_count("") == 0


def test_r1_palavra_com_muitas_vogais_repetidas():
    assert vowels_count("aaaaaaaaaa") == 10


def test_r1_vogal_repetida_seguida_de_y_final():
    assert vowels_count("aaay") == 4


def test_r1_palavra_mista_com_y_final_maiusculo():
    assert vowels_count("ACEDY") == 3
