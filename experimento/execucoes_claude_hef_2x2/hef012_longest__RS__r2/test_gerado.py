import pytest
from typing import List, Optional

from alvo import longest


# R1 — Retornar a string mais longa de uma lista; em empate, a primeira;
# retornar None para lista vazia.


# ---------------------------------------------------------------------------
# Caminho: lista vazia (if not strings: return None)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_vazia_retorna_none_tipo_none():
    resultado = longest([])
    assert resultado is None
    assert type(resultado) is type(None)


# ---------------------------------------------------------------------------
# Caminho: lista com um único elemento
# ---------------------------------------------------------------------------

def test_r1_um_elemento_retorna_o_proprio_elemento():
    assert longest(["a"]) == "a"


def test_r1_um_elemento_vazio_retorna_string_vazia():
    # String vazia é um valor válido (não é "lista vazia"): len == 0 == maxlen
    assert longest([""]) == ""


def test_r1_um_elemento_longo_retorna_o_proprio_elemento():
    assert longest(["abcdefghij"]) == "abcdefghij"


# ---------------------------------------------------------------------------
# Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_todas_de_mesmo_tamanho_retorna_primeira():
    assert longest(["a", "b", "c"]) == "a"


def test_r1_exemplo_docstring_retorna_a_mais_longa():
    assert longest(["a", "bb", "ccc"]) == "ccc"


# ---------------------------------------------------------------------------
# Caminho do laço: a mais longa está no início, meio e fim
# ---------------------------------------------------------------------------

def test_r1_mais_longa_no_inicio():
    assert longest(["aaaa", "b", "cc"]) == "aaaa"


def test_r1_mais_longa_no_meio():
    assert longest(["a", "bbbb", "cc"]) == "bbbb"


def test_r1_mais_longa_no_fim():
    assert longest(["a", "bb", "cccc"]) == "cccc"


# ---------------------------------------------------------------------------
# Empates: deve retornar a PRIMEIRA ocorrência (if len(s) == maxlen: return s)
# ---------------------------------------------------------------------------

def test_r1_empate_entre_dois_retorna_o_primeiro():
    assert longest(["xx", "yy"]) == "xx"


def test_r1_empate_entre_dois_retorna_o_primeiro_quando_segundo_vem_depois_do_maior():
    assert longest(["a", "bbb", "ccc"]) == "bbb"


def test_r1_empate_no_fim_retorna_primeiro_de_maior_tamanho():
    assert longest(["a", "bb", "cc", "dd"]) == "bb"


def test_r1_empate_todos_com_mesmo_tamanho_retorna_primeiro_nao_vazio():
    assert longest(["abc", "def", "ghi"]) == "abc"


def test_r1_empate_com_strings_distintas_de_mesmo_tamanho_preserva_identidade_da_primeira():
    entrada = ["ab", "cd"]
    assert longest(entrada) is entrada[0]


def test_r1_empate_repetido_mesmo_valor_retorna_valor_igual():
    assert longest(["zz", "zz", "zz"]) == "zz"


# ---------------------------------------------------------------------------
# Limites de comparação: len(s) == maxlen (lado verdadeiro e falso)
# ---------------------------------------------------------------------------

def test_r1_limite_um_caractere_maior_vence_menor():
    assert longest(["ab", "abc"]) == "abc"


def test_r1_limite_um_caractere_menor_nao_vence_maior():
    assert longest(["abc", "ab"]) == "abc"


def test_r1_limite_diferenca_de_um_entre_todos():
    assert longest(["a", "bb", "ccc", "dddd", "eeeee"]) == "eeeee"


def test_r1_limite_diferenca_de_um_com_empate_no_topo():
    assert longest(["aaaa", "bbbbb", "ccccc", "d"]) == "bbbbb"


# ---------------------------------------------------------------------------
# Strings vazias e mistas
# ---------------------------------------------------------------------------

def test_r1_todas_vazias_retorna_primeira_vazia():
    assert longest(["", "", ""]) == ""


def test_r1_vazia_no_inicio_nao_vence_nao_vazia():
    assert longest(["", "a"]) == "a"


def test_r1_vazia_no_fim_nao_atrapalha_maior():
    assert longest(["abc", ""]) == "abc"


def test_r1_mistura_vazias_e_nao_vazias_retorna_mais_longa():
    assert longest(["", "a", "", "bbb", ""]) == "bbb"


def test_r1_mistura_vazias_e_nao_vazias_retorna_primeira_do_maior_tamanho():
    assert longest(["", "x", "", "yy", "zz"]) == "yy"


# ---------------------------------------------------------------------------
# Caracteres especiais, unicode e espaços (comprimento em caracteres)
# ---------------------------------------------------------------------------

def test_r1_espacos_contam_como_caracteres():
    assert longest(["a", "   ", "bb"]) == "   "


def test_r1_unicode_comprimento_em_caracteres():
    assert longest(["ação", "ab"]) == "ação"


def test_r1_unicode_empate_retorna_primeiro():
    assert longest(["ção", "ação"]) == "ção"


def test_r1_quebras_de_linha_e_tabs_contam_como_caracteres():
    assert longest(["a\nb", "\t\t"]) == "a\nb"


# ---------------------------------------------------------------------------
# Strings longas
# ---------------------------------------------------------------------------

def test_r1_strings_longas_retorna_a_mais_longa():
    curta = "x" * 10
    longa = "y" * 1000
    assert longest([curta, longa]) == longa


def test_r1_strings_longas_empate_retorna_primeira():
    a = "x" * 500
    b = "y" * 500
    assert longest([a, b]) == a


# ---------------------------------------------------------------------------
# Lista grande (laço percorre muitos elementos)
# ---------------------------------------------------------------------------

def test_r1_lista_grande_retorna_a_mais_longa():
    entrada = ["a" * i for i in range(1, 201)]
    assert longest(entrada) == "a" * 200


def test_r1_lista_grande_com_empate_no_topo_retorna_primeira_do_topo():
    entrada = ["a"] * 50 + ["b" * 10, "c" * 10, "d" * 3]
    assert longest(entrada) == "b" * 10


# ---------------------------------------------------------------------------
# Entradas que não são lista de strings (comportamento atual não tratado)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_levanta_erro():
    with pytest.raises(TypeError):
        longest(None)


def test_r1_elemento_nao_string_levanta_erro():
    # len(5) lança TypeError dentro do gerador de max
    with pytest.raises(TypeError):
        longest(["abc", 5])


def test_r1_tupla_de_strings_funciona_como_iteravel():
    assert longest(("a", "bb", "ccc")) == "ccc"


def test_r1_iteravel_generator_funciona_como_lista():
    assert longest(s for s in ["a", "bb"]) == "bb"
