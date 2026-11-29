import pytest
from alvo import cycpattern_check


# R1 — Retorna True se a segunda palavra ou alguma de suas rotações
# for substring da primeira palavra; caso contrário, False.

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        ("abcd", "abd", False),
        ("hello", "ell", True),
        ("whassup", "psus", False),
        ("abab", "baa", True),
        ("efef", "eeff", False),
        ("himenss", "simen", True),
    ],
)
def test_r1_exemplos_da_docstring(a, b, esperado):
    assert cycpattern_check(a, b) is esperado


def test_r1_substring_direta_sem_rotacao_retorna_true():
    # b já é substring de a (rotação de índice zero)
    assert cycpattern_check("abcdef", "cde") is True


def test_r1_rotacao_do_final_para_o_inicio_retorna_true():
    # "bca" é rotação de "abc"; "bca" não aparece em "xxabcx"? Aparece como
    # rotação "cab" -> escolhemos caso em que a rotação "bca" existe em a
    assert cycpattern_check("xxbcaxx", "abc") is True


def test_r1_rotacao_nao_presente_retorna_false():
    # Rotações de "abc": "abc", "bca", "cab" — nenhuma aparece em "xyz"
    assert cycpattern_check("xyz", "abc") is False


def test_r1_b_igual_a_a_retorna_true():
    assert cycpattern_check("abc", "abc") is True


def test_r1_b_maior_que_a_retorna_false():
    # Uma substring não pode ser mais longa que a string que a contém
    assert cycpattern_check("ab", "abcd") is False


def test_r1_b_vazio_retorna_true():
    # String vazia é substring de qualquer string
    assert cycpattern_check("abc", "") is True


def test_r1_ambos_vazios_retorna_true():
    assert cycpattern_check("", "") is True


def test_r1_a_vazio_b_nao_vazio_retorna_false():
    assert cycpattern_check("", "a") is False


def test_r1_palavra_de_um_caractere_presente():
    assert cycpattern_check("xyz", "y") is True


def test_r1_palavra_de_um_caractere_ausente():
    assert cycpattern_check("xyz", "w") is False
