import pytest
from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_apple_pie_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: última "palavra" (após o último espaço) com 1 caractere
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_letra_maiuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc x") is True


def test_r1_letra_maiuscula_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc Q") is True


# ---------------------------------------------------------------------------
# R1 - Caminho: última palavra com mais de 1 caractere
# ---------------------------------------------------------------------------

def test_r1_palavra_de_dois_caracteres_retorna_false():
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_palavra_longa_retorna_false():
    assert check_if_last_char_is_a_letter("hello world") is False


def test_r1_palavra_de_dois_caracteres_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc de") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: última "palavra" de 1 caractere que não é letra
# ---------------------------------------------------------------------------

def test_r1_digito_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("1") is False


def test_r1_digito_isolado_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc 9") is False


def test_r1_simbolo_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("!") is False


def test_r1_simbolo_isolado_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc ?") is False


def test_r1_espaco_isolado_retorna_false():
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_somente_espacos_retorna_false():
    assert check_if_last_char_is_a_letter("   ") is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite da faixa ord(c.lower()) entre 97 ('a') e 122 ('z')
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_minusculo_retorna_true():
    # ord('a') == 97
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_limite_superior_z_minusculo_retorna_true():
    # ord('z') == 122
    assert check_if_last_char_is_a_letter("z") is True


def test_r1_limite_inferior_A_maiusculo_retorna_true():
    # 'A'.lower() == 'a' (97)
    assert check_if_last_char_is_a_letter("A") is True


def test_r1_limite_superior_Z_maiusculo_retorna_true():
    # 'Z'.lower() == 'z' (122)
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_caractere_logo_abaixo_de_a_retorna_false():
    # '`' tem ord 96, logo abaixo de 'a' (97)
    assert check_if_last_char_is_a_letter("`") is False


def test_r1_caractere_logo_acima_de_z_retorna_false():
    # '{' tem ord 123, logo acima de 'z' (122)
    assert check_if_last_char_is_a_letter("{") is False


def test_r1_caractere_logo_abaixo_de_A_maiusculo_retorna_false():
    # '@' tem ord 64, logo abaixo de 'A' (65); lower() não altera
    assert check_if_last_char_is_a_letter("@") is False


def test_r1_caractere_logo_acima_de_Z_maiusculo_retorna_false():
    # '[' tem ord 91, logo acima de 'Z' (90); lower() não altera
    assert check_if_last_char_is_a_letter("[") is False


# ---------------------------------------------------------------------------
# R1 - Caracteres não-ASCII
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_isolada_retorna_false():
    # 'é' tem ord 233, fora da faixa 97..122
    assert check_if_last_char_is_a_letter("é") is False


def test_r1_letra_acentuada_maiuscula_isolada_retorna_false():
    # 'É'.lower() == 'é' (233)
    assert check_if_last_char_is_a_letter("É") is False


# ---------------------------------------------------------------------------
# R1 - Separação por espaço: apenas ' ' é separador
# ---------------------------------------------------------------------------

def test_r1_tabulacao_nao_e_separador_retorna_false():
    # split(' ') não separa por '\t'; a "palavra" final é "abc\tx" (len 5)
    assert check_if_last_char_is_a_letter("abc\tx") is False


def test_r1_quebra_de_linha_nao_e_separador_retorna_false():
    # split(' ') não separa por '\n'; a "palavra" final é "abc\nx"
    assert check_if_last_char_is_a_letter("abc\nx") is False


# ---------------------------------------------------------------------------
# R1 - Espaços múltiplos e finais
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_antes_da_letra_retorna_true():
    # split(' ') gera strings vazias, mas o último elemento é 'x'
    assert check_if_last_char_is_a_letter("abc   x") is True


def test_r1_multiplos_espacos_finais_retorna_false():
    # último elemento vazio -> len 0
    assert check_if_last_char_is_a_letter("abc x  ") is False


def test_r1_um_espaco_final_apos_letra_retorna_false():
    assert check_if_last_char_is_a_letter("x ") is False


# ---------------------------------------------------------------------------
# R1 - Comportamento de tipo de retorno (bool estrito)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_bool_para_entrada_valida_true():
    assert type(check_if_last_char_is_a_letter("a")) is bool


def test_r1_retorno_e_bool_para_entrada_valida_false():
    assert type(check_if_last_char_is_a_letter("ab")) is bool
