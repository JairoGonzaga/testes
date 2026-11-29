import pytest
from alvo import check_if_last_char_is_a_letter


# R1 — O último caractere deve ser uma letra alfabética e não deve fazer parte de uma palavra
# ("palavra" = grupo de caracteres separados por espaço). Caso contrário, retorna False.


# --- Exemplos da docstring ---

def test_r1_exemplo_apple_pie_retorna_false():
    # "pie" é uma palavra com mais de uma letra; o 'e' final faz parte da palavra "pie"
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    # 'e' é uma palavra isolada (um único caractere separado por espaço)
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    # O último caractere é um espaço, não uma letra
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_exemplo_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# --- Valores-limite ---

def test_r1_unico_caractere_letra_isolada_retorna_true():
    # Um único caractere alfabético é uma palavra isolada (sem espaços ao redor)
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_unico_caractere_nao_letra_retorna_false():
    assert check_if_last_char_is_a_letter("1") is False


def test_r1_somente_espaco_retorna_false():
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("x y") is True


def test_r1_letra_colada_em_palavra_retorna_false():
    # 'z' faz parte da palavra "xyz"
    assert check_if_last_char_is_a_letter("xyz") is False


def test_r1_letra_isolada_com_dois_espacos_antes_retorna_true():
    assert check_if_last_char_is_a_letter("abc  d") is True


# --- Último caractere não alfabético ---

def test_r1_ultimo_caractere_digito_retorna_false():
    assert check_if_last_char_is_a_letter("abc 1") is False


def test_r1_ultimo_caractere_pontuacao_retorna_false():
    assert check_if_last_char_is_a_letter("abc d.") is False


def test_r1_ultimo_caractere_tab_retorna_false():
    assert check_if_last_char_is_a_letter("abc d\t") is False


# --- Caso de espaço final após letra isolada ---

def test_r1_letra_isolada_seguida_de_espaco_retorna_false():
    # O último caractere é espaço, logo não é letra
    assert check_if_last_char_is_a_letter("a ") is False
