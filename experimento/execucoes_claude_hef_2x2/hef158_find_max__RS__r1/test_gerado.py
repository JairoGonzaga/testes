import pytest
from alvo import find_max


# ---------------------------------------------------------------------------
# R1 — Retorna a palavra com maior número de caracteres únicos.
# Em empate, retorna a primeira em ordem lexicográfica.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_string():
    # Exemplo da docstring: "string" tem 6 caracteres únicos (maior)
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_docstring_empate_lexicografico():
    # "name", "enam" e "game" têm 4 caracteres únicos cada.
    # Empate -> ordem lexicográfica: "enam" < "game" < "name"
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_docstring_repeticao_nao_conta():
    # "aaaaaaa" tem apenas 1 caractere único, mas é a única com 1 e
    # "bb"/"cc" também têm 1: empate -> lexicograficamente "aaaaaaa"
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


# ---------------------------------------------------------------------------
# R1 — Caminhos de desempate (ordem lexicográfica)
# ---------------------------------------------------------------------------

def test_r1_desempate_retorna_menor_lexicograficamente_entre_empatadas():
    # Todas com 3 caracteres únicos
    assert find_max(["xyz", "abc", "mno"]) == "abc"


def test_r1_desempate_ordem_de_entrada_nao_importa():
    assert find_max(["mno", "xyz", "abc"]) == "abc"
    assert find_max(["abc", "mno", "xyz"]) == "abc"


def test_r1_desempate_prefixo_lexicografico():
    # "ab" < "abc": ambas com 2 caracteres únicos
    assert find_max(["abc", "ab"]) == "ab"


def test_r1_desempate_maiusculas_antes_de_minusculas():
    # Ordenação ASCII: 'A' (65) < 'a' (97)
    assert find_max(["a", "A"]) == "A"


# ---------------------------------------------------------------------------
# R1 — Maior número de caracteres únicos vence, independentemente do
# comprimento total da palavra
# ---------------------------------------------------------------------------

def test_r1_maior_unicos_vence_mesmo_sendo_mais_curta():
    # "abc" (3 únicos, len 3) vence "aaaaaaaaaa" (1 único, len 10)
    assert find_max(["aaaaaaaaaa", "abc"]) == "abc"


def test_r1_maior_unicos_vence_sobre_palavra_mais_longa_com_repeticoes():
    # "abcd" (4 únicos) vence "abababababab" (2 únicos, len 12)
    assert find_max(["abababababab", "abcd"]) == "abcd"


def test_r1_contagem_considera_caracteres_distintos_nao_posicoes():
    # "aabbcc" tem 3 únicos; "abcd" tem 4 -> "abcd" vence
    assert find_max(["aabbcc", "abcd"]) == "abcd"


# ---------------------------------------------------------------------------
# Valores-limite
# ---------------------------------------------------------------------------

def test_r1_limite_lista_com_um_elemento():
    assert find_max(["unico"]) == "unico"


def test_r1_limite_um_caractere_por_palavra():
    assert find_max(["b", "a", "c"]) == "a"


def test_r1_limite_palavra_vazia_tem_zero_unicos():
    # "" tem 0 caracteres únicos -> perde para qualquer palavra não vazia
    assert find_max(["", "a"]) == "a"


def test_r1_limite_todas_vazias_retorna_string_vazia():
    assert find_max(["", ""]) == ""


def test_r1_limite_vazia_com_mesma_contagem_nao_vazia_perde_por_ordem_lexicografica():
    # Ambas "" e "" não se aplicam aqui; comparar "" com palavra de 0 únicos
    # é impossível exceto com "", então validamos apenas o caso não vazio.
    assert find_max(["", "x"]) == "x"


def test_r1_limite_palavras_iguais_retorna_a_mesma():
    assert find_max(["abc", "abc", "abc"]) == "abc"


def test_r1_limite_duas_palavras_com_mesma_contagem_menor_lexicograficamente():
    assert find_max(["zz", "yy"]) == "yy"


# ---------------------------------------------------------------------------
# Caracteres especiais e não ASCII
# ---------------------------------------------------------------------------

def test_r1_caracteres_numericos_e_simbolos_contam_como_unicos():
    # "1!2@3#" tem 6 únicos; "abc" tem 3
    assert find_max(["abc", "1!2@3#"]) == "1!2@3#"


def test_r1_caracteres_unicode_contam_como_unicos():
    # "ção" tem 3 únicos; "abc" tem 3 -> empate -> "abc" < "ção"
    assert find_max(["ção", "abc"]) == "abc"
    # "ção" (3) vence "ab" (2)
    assert find_max(["ab", "ção"]) == "ção"


def test_r1_espacos_contam_como_caractere():
    # "a b" tem 3 únicos ('a', ' ', 'b'); "abc" tem 3 -> ' ' (32) < 'a'?
    # Comparação lexicográfica: "a b" vs "abc" -> ' ' (32) < 'b' (98), logo "a b" < "abc"
    assert find_max(["abc", "a b"]) == "a b"


# ---------------------------------------------------------------------------
# Entradas inválidas / não tratadas explicitamente
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_index_error():
    # sorted([])[0] -> IndexError
    with pytest.raises(IndexError):
        find_max([])


def test_r1_elemento_nao_string_levanta_type_error():
    # set(123) -> TypeError
    with pytest.raises(TypeError):
        find_max([123, "abc"])


def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        find_max(["abc", None])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        find_max(None)
