"""Testes de regressão para check_if_last_char_is_a_letter.

Fixam o comportamento atual da função (em produção). Qualquer mudança futura
que altere o resultado para essas entradas fará o teste falhar.
"""

import pytest

from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_apple_pie_retorna_false():
    # última palavra "pie" tem mais de 1 caractere -> parte de palavra
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    # última "palavra" é a letra isolada "e" -> True
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    # split(' ') gera "" como último elemento -> len != 1 -> False
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# ---------------------------------------------------------------------------
# R1 — Ramo `len(check) == 1` (comparação de tamanho, valores-limite)
# ---------------------------------------------------------------------------

def test_r1_tamanho_zero_retorna_false():
    # string só com espaço gera ["", ""] -> último elemento vazio
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_tamanho_um_letra_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_tamanho_dois_retorna_false():
    # limite superior: len == 2 deve falhar
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_tamanho_dois_palavra_separada_retorna_false():
    assert check_if_last_char_is_a_letter("x ab") is False


# ---------------------------------------------------------------------------
# R1 — Ramo `97 <= ord(check.lower()) <= 122` (limites ASCII de a..z)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_minusculo_retorna_true():
    # ord('a') == 97 (limite inferior incluso)
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_limite_superior_z_minusculo_retorna_true():
    # ord('z') == 122 (limite superior incluso)
    assert check_if_last_char_is_a_letter("z") is True


def test_r1_abaixo_do_limite_inferior_retorna_false():
    # '`' tem ord 96 (logo abaixo de 'a')
    assert check_if_last_char_is_a_letter("`") is False


def test_r1_acima_do_limite_superior_retorna_false():
    # '{' tem ord 123 (logo acima de 'z')
    assert check_if_last_char_is_a_letter("{") is False


def test_r1_letra_maiuscula_a_retorna_true():
    # lower() converte para minúsculo antes da checagem
    assert check_if_last_char_is_a_letter("A") is True


def test_r1_letra_maiuscula_z_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_maiuscula_fora_do_intervalo_retorna_false():
    # '@' tem ord 64, abaixo de 'A'
    assert check_if_last_char_is_a_letter("@") is False


def test_r1_digito_retorna_false():
    # '0' tem ord 48
    assert check_if_last_char_is_a_letter("0") is False


def test_r1_digito_nove_retorna_false():
    assert check_if_last_char_is_a_letter("9") is False


def test_r1_caractere_especial_retorna_false():
    assert check_if_last_char_is_a_letter("!") is False


def test_r1_espaco_isolado_como_ultimo_retorna_false():
    assert check_if_last_char_is_a_letter("a ") is False


# ---------------------------------------------------------------------------
# R1 — Não-letra como último caractere de palavra isolada
# ---------------------------------------------------------------------------

def test_r1_ultimo_char_nao_letra_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("apple 1") is False


def test_r1_letra_isolada_precedida_de_simbolo_retorna_true():
    # a palavra final é "e" (isolada) mesmo com símbolo antes, separado por espaço
    assert check_if_last_char_is_a_letter("x-y e") is True


# ---------------------------------------------------------------------------
# R1 — Entradas com espaços múltiplos e espaço final
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_antes_de_letra_retorna_true():
    # split(' ') produz elementos vazios, mas o último é "e"
    assert check_if_last_char_is_a_letter("apple   e") is True


def test_r1_espacos_multiplos_no_final_retorna_false():
    assert check_if_last_char_is_a_letter("apple e  ") is False


def test_r1_apenas_letra_com_espacos_antes_retorna_true():
    assert check_if_last_char_is_a_letter("   q") is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (tipo errado)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_attribute_error():
    # None não possui .split -> AttributeError
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(None)


def test_r1_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(123)


def test_r1_lista_levanta_attribute_error():
    # lista não possui método split
    with pytest.raises(AttributeError):
        check_if_last_char_is_a_letter(["a", "b"])
