import pytest
from alvo import find_max


# R1 — Retornar a palavra com maior número de caracteres únicos.

def test_r1_exemplo_docstring_string():
    # find_max(["name", "of", "string"]) == "string"
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_docstring_enam():
    # find_max(["name", "enam", "game"]) == "enam"
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_docstring_aaaaaaa():
    # find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


def test_r1_palavra_com_mais_caracteres_unicos_vence_palavra_mais_longa():
    # "aaaaaaa" tem 7 caracteres mas 1 único; "abc" tem 3 únicos e deve vencer.
    assert find_max(["aaaaaaa", "abc"]) == "abc"


def test_r1_palavra_unica_na_lista_e_retornada():
    assert find_max(["xyz"]) == "xyz"


def test_r1_palavra_com_mais_unicos_no_meio_da_lista():
    assert find_max(["ab", "abcd", "abc"]) == "abcd"


def test_r1_palavra_com_mais_unicos_no_fim_da_lista():
    assert find_max(["a", "ab", "abc"]) == "abc"


def test_r1_contagem_considera_caracteres_distintos_nao_tamanho():
    # "hello" tem 4 únicos (h,e,l,o); "world" tem 5 (w,o,r,l,d) -> "world"
    assert find_max(["hello", "world"]) == "world"


# R1 (desempate) — Em empate de caracteres únicos, a ordem lexicográfica decide.

def test_r1_desempate_lexicografico_menor_primeiro():
    # "abc" e "cab" têm 3 únicos cada; "abc" < "cab".
    assert find_max(["cab", "abc"]) == "abc"


def test_r1_desempate_lexicografico_independe_da_ordem_de_entrada():
    assert find_max(["abc", "cab"]) == "abc"


def test_r1_desempate_lexicografico_com_varios_empatados():
    # "bca", "abc", "cab" empatam com 3 únicos; "abc" é o menor lexicograficamente.
    assert find_max(["bca", "cab", "abc"]) == "abc"


def test_r1_desempate_lexicografico_prefixo_vem_antes():
    # "ab" e "abc" têm 2 e 3 únicos, então não empatam; testa prefixo com mesmo nº de únicos:
    # "aa" (1 único) e "a" (1 único): "a" < "aa" lexicograficamente.
    assert find_max(["aa", "a"]) == "a"


def test_r1_desempate_lexicografico_sensivel_a_maiusculas():
    # Ordem ASCII: maiúsculas ("A"=65) vêm antes de minúsculas ("a"=97).
    assert find_max(["a", "A"]) == "A"


def test_r1_desempate_lexicografico_com_caracteres_repetidos():
    # "aabb" tem 2 únicos, "cd" tem 2 únicos; "aabb" < "cd".
    assert find_max(["cd", "aabb"]) == "aabb"


# Valores-limite de contagem de caracteres únicos.

def test_r1_limite_palavra_vazia_tem_zero_unicos_e_perde():
    # "" tem 0 únicos; qualquer palavra não vazia vence.
    assert find_max(["", "a"]) == "a"


def test_r1_limite_todas_vazias_retorna_string_vazia():
    assert find_max(["", ""]) == ""


def test_r1_limite_um_caractere_versus_dois_caracteres_unicos():
    assert find_max(["a", "ab"]) == "ab"


def test_r1_limite_dois_caracteres_iguais_versus_um_unico():
    # "aa" tem 1 único; "b" tem 1 único; empate -> lexicográfico: "aa" < "b".
    assert find_max(["b", "aa"]) == "aa"


def test_r1_limite_diferenca_de_um_caractere_unico():
    # "abc" (3 únicos) vence "abb" (2 únicos) mesmo sendo lexicograficamente maior.
    assert find_max(["abb", "abc"]) == "abc"


def test_r1_limite_mesmo_numero_de_unicos_diferentes_tamanhos():
    # "ab" (2 únicos, len 2) e "aabbc" (3 únicos)... ajustado: "aabb" (2 únicos) vs "ab" (2 únicos)
    # empate -> "ab" < "aabb"? Não: "aabb" < "ab" (segundo caractere 'a' < 'b').
    assert find_max(["ab", "aabb"]) == "aabb"


# Entradas com caracteres não alfabéticos e casos de borda.

def test_r1_caracteres_numericos_contam_como_unicos():
    assert find_max(["111", "123"]) == "123"


def test_r1_espacos_contam_como_caracteres():
    # "a b" tem 3 únicos (a, espaço, b); "abc" tem 3 únicos; empate -> " " (32) < "a" (97)
    # comparação lexicográfica: "a b" vs "abc": 2º char ' ' (32) < 'b' (98) -> "a b" vence.
    assert find_max(["abc", "a b"]) == "a b"


def test_r1_unicode_contado_por_codepoint():
    # "ção" tem 3 únicos; "abc" tem 3 únicos; "abc" < "ção" (a=97 < c=99).
    assert find_max(["ção", "abc"]) == "abc"


def test_r1_lista_com_palavras_iguais_retorna_a_palavra():
    assert find_max(["abc", "abc", "abc"]) == "abc"


# Entradas inválidas (comportamento atual: sem validação explícita).

def test_r1_entrada_lista_vazia_levanta_index_error():
    # sorted([]) -> [] e [0] levanta IndexError.
    with pytest.raises(IndexError):
        find_max([])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        find_max(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        find_max(42)


def test_r1_elementos_nao_string_levantam_type_error():
    # set(123) levanta TypeError ao calcular len(set(x)).
    with pytest.raises(TypeError):
        find_max([123, 456])
