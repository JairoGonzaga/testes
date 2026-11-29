"""Testes de regressão para longest() — fixam o comportamento atual em produção."""
import pytest

from alvo import longest


# R1 — Retorna o mais longo da lista; em empate, o primeiro; None se lista vazia.

def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert longest(["a"]) == "a"


def test_r1_lista_com_um_elemento_vazio_retorna_string_vazia():
    assert longest([""]) == ""


def test_r1_todas_strings_com_mesmo_tamanho_retorna_a_primeira():
    assert longest(["a", "b", "c"]) == "a"


def test_r1_retorna_a_mais_longa_quando_ultima_e_a_maior():
    assert longest(["a", "bb", "ccc"]) == "ccc"


def test_r1_retorna_a_mais_longa_quando_primeira_e_a_maior():
    assert longest(["ccc", "bb", "a"]) == "ccc"


def test_r1_retorna_a_mais_longa_quando_esta_no_meio():
    assert longest(["a", "bbb", "cc"]) == "bbb"


def test_r1_empate_no_maximo_retorna_a_primeira_ocorrencia():
    assert longest(["a", "bb", "cc", "d"]) == "bb"


def test_r1_empate_no_maximo_com_maximo_no_inicio_retorna_primeira():
    assert longest(["aaa", "bbb", "c"]) == "aaa"


def test_r1_empate_no_maximo_com_maximo_no_fim_retorna_primeira_do_maximo():
    assert longest(["x", "yy", "zz"]) == "yy"


def test_r1_strings_vazias_entre_nao_vazias():
    assert longest(["", "", "a", ""]) == "a"


def test_r1_todas_strings_vazias_retorna_primeira_vazia():
    assert longest(["", "", ""]) == ""


def test_r1_string_vazia_seguida_de_nao_vazia():
    assert longest(["", "x"]) == "x"


def test_r1_string_nao_vazia_seguida_de_vazia():
    assert longest(["x", ""]) == "x"


def test_r1_diferenca_de_um_caractere_no_limite():
    assert longest(["abcd", "abcde"]) == "abcde"


def test_r1_diferenca_de_um_caractere_invertida():
    assert longest(["abcde", "abcd"]) == "abcde"


def test_r1_strings_com_espacos_e_caracteres_especiais():
    assert longest(["a b", "  ", "!!!"]) == "a b"


def test_r1_strings_unicode_contam_caracteres_nao_bytes():
    assert longest(["é", "ab"]) == "ab"
    assert longest(["ação", "xyz"]) == "ação"


def test_r1_strings_com_mesmo_tamanho_unicode_retorna_primeira():
    assert longest(["ção", "pão"]) == "ção"


def test_r1_lista_grande_com_maximo_unico():
    entrada = ["a" * i for i in range(1, 101)]
    assert longest(entrada) == "a" * 100




def test_r1_nao_modifica_lista_de_entrada():
    entrada = ["a", "bb", "ccc"]
    copia = list(entrada)
    longest(entrada)
    assert entrada == copia


def test_r1_retorna_o_proprio_objeto_da_lista():
    s = "bb"
    entrada = ["a", s, "c"]
    assert longest(entrada) is s


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([], None),
        (["a", "b", "c"], "a"),
        (["a", "bb", "ccc"], "ccc"),
        (["ccc", "bb", "a"], "ccc"),
        (["a", "bb", "cc", "d"], "bb"),
        (["", "", ""], ""),
        (["", "x"], "x"),
    ],
)
def test_r1_casos_parametrizados(entrada, esperado):
    assert longest(entrada) == esperado
