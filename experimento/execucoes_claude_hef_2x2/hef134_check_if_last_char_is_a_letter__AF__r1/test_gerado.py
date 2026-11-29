import pytest

from alvo import check_if_last_char_is_a_letter


# R1 — Retorna True se o último caractere é alfabético e NÃO faz parte de uma palavra
# (palavra = grupo de caracteres separados por espaço). Caso contrário, False.


def test_r1_exemplo_apple_pie_retorna_false():
    # "e" final faz parte da palavra "pie"
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    # "e" final é uma palavra isolada de um caractere
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_com_espaco_final_retorna_false():
    # Último caractere é espaço, não é letra
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


def test_r1_unica_letra_isolada_retorna_true():
    # Uma única letra é uma palavra de um caractere, logo não faz parte de palavra maior
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_unica_letra_maiuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_colada_em_palavra_retorna_false():
    # Palavra "a" isolada seria True; "ba" é uma palavra inteira com último caractere letra
    assert check_if_last_char_is_a_letter("ba") is False


def test_r1_somente_espaco_retorna_false():
    # Último caractere não é alfabético
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_ultimo_caractere_digito_retorna_false():
    # Dígito não é caractere alfabético
    assert check_if_last_char_is_a_letter("abc 1") is False


def test_r1_ultimo_caractere_pontuacao_retorna_false():
    # Pontuação não é caractere alfabético
    assert check_if_last_char_is_a_letter("abc x!") is False


def test_r1_letra_isolada_precedida_de_multiplos_espacos_retorna_true():
    # Palavras são separadas por espaço; "b" é palavra isolada
    assert check_if_last_char_is_a_letter("a   b") is True


def test_r1_letra_isolada_apos_palavra_sem_espaco_retorna_false():
    # "xb" é palavra inteira; "b" não está isolada
    assert check_if_last_char_is_a_letter("xb") is False


def test_r1_letra_isolada_no_inicio_da_string_retorna_true():
    assert check_if_last_char_is_a_letter("x y") is True


@pytest.mark.parametrize(
    "txt",
    [
        "apple pie",
        "hello world",
        "abc",
        "",
    ],
)
def test_r1_casos_que_retornam_false(txt):
    assert check_if_last_char_is_a_letter(txt) is False


@pytest.mark.parametrize(
    "txt",
    [
        "apple pi e",
        "a",
        "x y",
        "a b c",
    ],
)
def test_r1_casos_que_retornam_true(txt):
    assert check_if_last_char_is_a_letter(txt) is True
