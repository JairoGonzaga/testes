import pytest
from alvo import find_max


# R1 — Retorna a palavra com maior número de caracteres únicos

def test_r1_exemplo_string_com_mais_caracteres_unicos():
    # "string" tem 6 caracteres únicos; "name" e "of" têm menos
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_anagramas_desempate_lexicografico():
    # "name", "enam" e "game" têm 4 caracteres únicos cada;
    # "enam" é o primeiro em ordem lexicográfica
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_palavra_repetida_prevalece_pela_unicidade():
    # "aaaaaaa" tem 1 caractere único, mas é a palavra com mais caracteres únicos
    # entre ["aaaaaaa", "bb", "cc"] não: "bb" e "cc" também têm 1; desempate lexicográfico
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


def test_r1_palavra_unica_na_lista_e_retornada():
    assert find_max(["abc"]) == "abc"


def test_r1_maior_numero_de_unicos_vence_mesmo_sendo_mais_longa_em_outra():
    # "abcd" tem 4 únicos; "aabbccdd" tem 4 únicos também, mas "abcd" < "aabbccdd"?
    # Ordem lexicográfica: "aabbccdd" < "abcd" -> o resultado deve ser "aabbccdd"
    assert find_max(["abcd", "aabbccdd"]) == "aabbccdd"


def test_r1_palavra_com_mais_unicos_vence_palavra_mais_curta_com_menos_unicos():
    # "xyz" tem 3 únicos; "aab" tem 2 únicos
    assert find_max(["aab", "xyz"]) == "xyz"


# R1 — Desempate: ordem lexicográfica entre empatados

def test_r1_desempate_retorna_lexicograficamente_menor():
    assert find_max(["zyx", "abc", "mno"]) == "abc"


def test_r1_desempate_com_iguais_em_unicos_mas_ordem_diferente_da_entrada():
    assert find_max(["bca", "abc", "cab"]) == "abc"


def test_r1_desempate_prefixo_vem_antes():
    # "ab" < "abc" lexicograficamente; ambos têm 2 únicos
    assert find_max(["abc", "ab"]) == "ab"


# R1 — Valores-limite

def test_r1_lista_com_uma_palavra_de_um_caractere():
    assert find_max(["a"]) == "a"


def test_r1_palavras_com_um_caractere_retorna_menor_lexicograficamente():
    assert find_max(["c", "a", "b"]) == "a"


def test_r1_todas_palavras_com_mesmo_numero_de_unicos_retorna_menor_lexicografico():
    assert find_max(["ba", "ab", "ca"]) == "ab"


def test_r1_palavra_com_todos_caracteres_repetidos_nao_vence_palavra_com_mais_unicos():
    assert find_max(["aaaa", "ab"]) == "ab"


def test_r1_palavra_vazia_na_lista_tem_zero_unicos():
    # Limite: string vazia tem 0 caracteres únicos e não deve vencer uma não vazia
    assert find_max(["", "a"]) == "a"
