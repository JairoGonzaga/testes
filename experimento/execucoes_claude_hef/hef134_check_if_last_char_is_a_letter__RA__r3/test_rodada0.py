"""Testes de regressão para check_if_last_char_is_a_letter.

Fixam o comportamento atual da função (em produção). Qualquer mudança
que altere o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_apple_pie_retorna_false():
    # Última letra faz parte da palavra "pie"
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    # "e" é uma palavra isolada de um caractere
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    # Espaço final faz o último "token" ser vazio
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_exemplo_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# ---------------------------------------------------------------------------
# R1 — Caminho verdadeiro: palavra de um caractere, letra
# ---------------------------------------------------------------------------

def test_r1_letra_minuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_letra_maiuscula_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc x") is True


def test_r1_letra_isolada_maiuscula_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc Q") is True


def test_r1_apenas_uma_letra_sem_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("q") is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de ord(check.lower()) (97 = 'a', 122 = 'z')
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_minusculo_retorna_true():
    # ord('a') == 97
    assert check_if_last_char_is_a_letter("x a") is True


def test_r1_limite_superior_z_minusculo_retorna_true():
    # ord('z') == 122
    assert check_if_last_char_is_a_letter("x z") is True


def test_r1_limite_inferior_A_maiusculo_retorna_true():
    # 'A'.lower() == 'a' -> ord 97
    assert check_if_last_char_is_a_letter("x A") is True


def test_r1_limite_superior_Z_maiusculo_retorna_true():
    # 'Z'.lower() == 'z' -> ord 122
    assert check_if_last_char_is_a_letter("x Z") is True


def test_r1_caractere_antes_de_a_retorna_false():
    # '`' tem ord 96, imediatamente abaixo de 'a'
    assert check_if_last_char_is_a_letter("x `") is False


def test_r1_caractere_apos_z_retorna_false():
    # '{' tem ord 123, imediatamente acima de 'z'
    assert check_if_last_char_is_a_letter("x {") is False


def test_r1_caractere_antes_de_A_maiusculo_retorna_false():
    # '@' tem ord 64, abaixo de 'A' (65) — mas lower() de '@' é '@' (64 < 97)
    assert check_if_last_char_is_a_letter("x @") is False


def test_r1_caractere_apos_Z_maiusculo_retorna_false():
    # '[' tem ord 91, entre 'Z' e 'a'; lower() não altera -> 91 < 97
    assert check_if_last_char_is_a_letter("x [") is False


# ---------------------------------------------------------------------------
# R1 — Caminho falso: palavra de um caractere, não letra
# ---------------------------------------------------------------------------

def test_r1_digito_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc 1") is False


def test_r1_digito_zero_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("0") is False


def test_r1_simbolo_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc !") is False


def test_r1_espaco_isolado_retorna_false():
    # Último token após split(' ') é "" -> len 0
    assert check_if_last_char_is_a_letter("abc  ") is False


def test_r1_underscore_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc _") is False


def test_r1_letra_acentuada_isolada_retorna_false():
    # 'é' tem ord 233 > 122
    assert check_if_last_char_is_a_letter("abc é") is False


def test_r1_unicode_nao_latino_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc α") is False


# ---------------------------------------------------------------------------
# R1 — Caminho falso: último token com mais de um caractere
# ---------------------------------------------------------------------------

def test_r1_ultima_palavra_com_duas_letras_retorna_false():
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_ultima_palavra_longa_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_ultima_palavra_com_duas_letras_apos_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc de") is False


def test_r1_ultima_palavra_com_letra_e_digito_retorna_false():
    assert check_if_last_char_is_a_letter("abc a1") is False


def test_r1_ultima_palavra_com_letra_e_simbolo_retorna_false():
    assert check_if_last_char_is_a_letter("abc a!") is False


# ---------------------------------------------------------------------------
# R1 — Espaços finais e múltiplos espaços
# ---------------------------------------------------------------------------

def test_r1_espaco_final_apos_letra_isolada_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_multiplos_espacos_finais_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e   ") is False


def test_r1_multiplos_espacos_entre_palavras_com_letra_isolada_retorna_true():
    # split(' ') gera tokens vazios no meio, mas o último é "e"
    assert check_if_last_char_is_a_letter("apple   e") is True


def test_r1_apenas_espacos_retorna_false():
    assert check_if_last_char_is_a_letter("   ") is False


def test_r1_apenas_um_espaco_retorna_false():
    assert check_if_last_char_is_a_letter(" ") is False


# ---------------------------------------------------------------------------
# R1 — Separador não é espaço (tab/newline não dividem palavras)
# ---------------------------------------------------------------------------

def test_r1_tab_nao_separa_palavras_retorna_false():
    # "a\tb" é um único token de tamanho 3
    assert check_if_last_char_is_a_letter("a\tb") is False


def test_r1_newline_nao_separa_palavras_retorna_false():
    assert check_if_last_char_is_a_letter("a\nb") is False


def test_r1_letra_apos_tab_sem_espaco_retorna_false():
    # "\tb" é um token de tamanho 2
    assert check_if_last_char_is_a_letter("\tb") is False


def test_r1_letra_isolada_apos_tab_e_espaco_retorna_true():
    # Tab permanece no token anterior; o último token é "b"
    assert check_if_last_char_is_a_letter("a\t b") is True


def test_r1_tab_final_isolado_retorna_false():
    # "\t" é um único caractere, mas não é letra
    assert check_if_last_char_is_a_letter("abc \t") is False


# ---------------------------------------------------------------------------
# Entradas inválidas (tipo não-string) — comportamento atual: exceção
# ---------------------------------------------------------------------------

def test_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(None)


def test_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(123)


def test_entrada_lista_levanta_attribute_error():
    # list não tem .split(' ') com a mesma semântica de str
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(["a", "b"])


def test_entrada_bytes_levanta_type_error():
    # bytes.split(' ') com str argumento -> TypeError
    with pytest.raises(TypeError):
        check_if_last_char_is_a_letter(b"a b")
