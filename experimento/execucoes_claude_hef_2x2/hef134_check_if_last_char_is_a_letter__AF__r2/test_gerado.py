import pytest

from alvo import check_if_last_char_is_a_letter


# R1 — Retorna True se o último caractere for letra alfabética e NÃO fizer
# parte de uma palavra (palavras são grupos de caracteres separados por espaço).
# Retorna False caso contrário.


# --- Exemplos da docstring ---

def test_r1_exemplo_apple_pie_retorna_false():
    # "e" faz parte da palavra "pie"
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    # "e" é uma palavra isolada (um único caractere entre espaços)
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_espaco_final_retorna_false():
    # Último caractere é espaço, não letra
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_exemplo_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# --- Casos de letra isolada ---

def test_r1_letra_unica_sozinha_retorna_true():
    # Uma única letra forma uma palavra de um caractere, não faz parte de palavra maior
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_letra_isolada_no_inicio_retorna_true():
    assert check_if_last_char_is_a_letter("a b") is True


def test_r1_letra_isolada_maiuscula_retorna_true():
    assert check_if_last_char_is_a_letter("apple pi E") is True


# --- Letra que faz parte de palavra ---

def test_r1_ultima_letra_de_palavra_retorna_false():
    assert check_if_last_char_is_a_letter("hello") is False


def test_r1_ultima_letra_de_palavra_composta_retorna_false():
    assert check_if_last_char_is_a_letter("abc de") is False


# --- Último caractere não alfabético ---

def test_r1_ultimo_caractere_digito_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi 3") is False


def test_r1_ultimo_caractere_pontuacao_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e.") is False


def test_r1_ultimo_caractere_espaco_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("a ") is False


# --- Valores-limite ---

def test_r1_apenas_espaco_retorna_false():
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_apenas_multiplos_espacos_retorna_false():
    assert check_if_last_char_is_a_letter("   ") is False


def test_r1_letra_precedida_de_espacos_multiplos_retorna_true():
    # Palavras são separadas por espaço; a letra isolada não pertence a palavra maior
    assert check_if_last_char_is_a_letter("apple   z") is True


def test_r1_letra_colada_em_palavra_com_espacos_antes_retorna_false():
    assert check_if_last_char_is_a_letter("apple piez") is False
