import pytest
from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_apple_pie_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_exemplo_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# ---------------------------------------------------------------------------
# R1 — Caminho "letra isolada" (len == 1 e 97 <= ord(lower) <= 122)
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_isolada_inicio_do_alfabeto_retorna_true():
    # 'a' tem ord == 97: limite inferior inclusivo
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_letra_minuscula_isolada_fim_do_alfabeto_retorna_true():
    # 'z' tem ord == 122: limite superior inclusivo
    assert check_if_last_char_is_a_letter("z") is True


def test_r1_letra_maiuscula_isolada_inicio_retorna_true():
    # 'A' -> lower 'a' (97): converte para minúscula antes de comparar
    assert check_if_last_char_is_a_letter("A") is True


def test_r1_letra_maiuscula_isolada_fim_retorna_true():
    # 'Z' -> lower 'z' (122)
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_isolada_meio_do_alfabeto_retorna_true():
    assert check_if_last_char_is_a_letter("m") is True
    assert check_if_last_char_is_a_letter("M") is True


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("x y") is True
    assert check_if_last_char_is_a_letter("hello q") is True


def test_r1_letra_isolada_apos_varios_espacos_retorna_true():
    # split(' ') gera strings vazias, mas o último elemento é a letra isolada
    assert check_if_last_char_is_a_letter("a  b") is True


# ---------------------------------------------------------------------------
# R1 — Caminho "parte de palavra" (len > 1 na última palavra)
# ---------------------------------------------------------------------------

def test_r1_ultima_palavra_com_duas_letras_retorna_false():
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_ultima_palavra_longa_retorna_false():
    assert check_if_last_char_is_a_letter("hello world") is False


def test_r1_letra_final_colada_em_palavra_retorna_false():
    # 'pie' termina com letra mas faz parte de palavra
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_letra_final_colada_em_palavra_sem_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc") is False


# ---------------------------------------------------------------------------
# R1 — Caminho "último caractere não é letra" (len == 1, ord fora do intervalo)
# ---------------------------------------------------------------------------

def test_r1_digito_isolado_retorna_false():
    # '0' ord == 48 < 97
    assert check_if_last_char_is_a_letter("0") is False
    assert check_if_last_char_is_a_letter("apple 9") is False


def test_r1_simbolo_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("!") is False
    assert check_if_last_char_is_a_letter("apple !") is False


def test_r1_caractere_logo_antes_do_intervalo_retorna_false():
    # '`' tem ord == 96, imediatamente abaixo de 'a' (97)
    assert check_if_last_char_is_a_letter("`") is False
    assert check_if_last_char_is_a_letter("x `") is False


def test_r1_caractere_logo_apos_intervalo_retorna_false():
    # '{' tem ord == 123, imediatamente acima de 'z' (122)
    assert check_if_last_char_is_a_letter("{") is False
    assert check_if_last_char_is_a_letter("x {") is False


def test_r1_caractere_logo_antes_do_intervalo_maiusculas_retorna_false():
    # '@' tem ord == 64, abaixo de 'A'; lower() não o leva ao intervalo
    assert check_if_last_char_is_a_letter("@") is False


def test_r1_caractere_logo_apos_intervalo_maiusculas_retorna_false():
    # '[' tem ord == 91, acima de 'Z' (90); lower() não o altera
    assert check_if_last_char_is_a_letter("[") is False


def test_r1_caractere_de_quebra_de_linha_isolado_retorna_false():
    # Só espaço é separador; '\n' isolado não é letra
    assert check_if_last_char_is_a_letter("\n") is False
    assert check_if_last_char_is_a_letter("a \n") is False


def test_r1_tab_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("\t") is False


# ---------------------------------------------------------------------------
# R1 — Caracteres não ASCII (fora do intervalo 97..122 mesmo após lower())
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_isolada_retorna_false():
    # 'é' ord == 233 > 122
    assert check_if_last_char_is_a_letter("é") is False
    assert check_if_last_char_is_a_letter("a é") is False


def test_r1_letra_acentuada_maiuscula_isolada_retorna_false():
    # 'É'.lower() == 'é' (233)
    assert check_if_last_char_is_a_letter("É") is False


def test_r1_letra_cedilha_isolada_retorna_false():
    assert check_if_last_char_is_a_letter("ç") is False


# ---------------------------------------------------------------------------
# R1 — Espaço como último caractere (split gera string vazia no fim)
# ---------------------------------------------------------------------------

def test_r1_somente_espaco_retorna_false():
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_multiplos_espacos_retorna_false():
    assert check_if_last_char_is_a_letter("   ") is False


def test_r1_letra_seguida_de_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("a ") is False
    assert check_if_last_char_is_a_letter("apple pi e ") is False


# ---------------------------------------------------------------------------
# R1 — Tipos de retorno (fixação do bool explícito)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_bool_true():
    assert type(check_if_last_char_is_a_letter("a")) is bool


def test_r1_retorno_e_bool_false():
    assert type(check_if_last_char_is_a_letter("ab")) is bool
