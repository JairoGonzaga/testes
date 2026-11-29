import pytest
from alvo import find_max


# R1 — Retorna a palavra com o maior número de caracteres únicos

def test_r1_exemplo_string_com_mais_caracteres_unicos():
    # "string" tem 6 caracteres únicos, "name" tem 4 e "of" tem 2
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_anagramas_desempate_lexicografico():
    # "name", "enam" e "game" têm 4 caracteres únicos cada.
    # Pela regra de desempate, "enam" vem primeiro em ordem lexicográfica.
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_palavra_com_caracteres_repetidos_perde_para_mais_unicos():
    # "aaaaaaa" tem apenas 1 caractere único; "bb" e "cc" também têm 1.
    # Empate entre todas: a de menor ordem lexicográfica é "aaaaaaa".
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


def test_r1_palavra_unica_na_lista_e_retornada():
    assert find_max(["abc"]) == "abc"


def test_r1_palavra_com_mais_unicos_vence_mesmo_sendo_mais_longa_em_repeticoes():
    # "abcd" tem 4 únicos; "aaaaaaaaaa" tem apenas 1, apesar de ser mais longa.
    assert find_max(["aaaaaaaaaa", "abcd"]) == "abcd"


# R2 — Em caso de empate no número de caracteres únicos, retorna a
#      palavra que vem primeiro em ordem lexicográfica

def test_r2_empate_retorna_menor_lexicograficamente_independente_da_ordem_da_lista():
    # "cab", "abc" e "bca" têm 3 únicos cada; "abc" é a menor lexicograficamente.
    assert find_max(["cab", "abc", "bca"]) == "abc"


def test_r2_empate_com_duas_palavras_retorna_a_primeira_lexicograficamente():
    assert find_max(["zy", "ab"]) == "ab"


def test_r2_empate_com_prefixo_retorna_a_mais_curta_lexicograficamente():
    # "ab" e "abc" têm 2 únicos cada; "ab" é menor lexicograficamente.
    assert find_max(["abc", "ab"]) == "ab"


# R1/R2 — Valores-limite e casos de fronteira

def test_r1_r2_lista_com_palavras_iguais_retorna_a_propria_palavra():
    assert find_max(["abc", "abc", "abc"]) == "abc"


def test_r1_palavra_de_um_unico_caractere():
    assert find_max(["a", "b", "c"]) == "a"


def test_r1_r2_maximo_de_unicos_com_letras_maiusculas_e_minusculas_distintas():
    # "Aa" tem 2 caracteres únicos ('A' e 'a'); "aa" tem 1.
    assert find_max(["aa", "Aa"]) == "Aa"
