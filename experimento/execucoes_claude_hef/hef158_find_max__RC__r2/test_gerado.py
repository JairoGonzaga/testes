import pytest
from alvo import find_max


# ---------------------------------------------------------------------------
# R1 — Retorna a palavra com maior número de caracteres únicos (set de chars).
# Em empate, retorna a primeira em ordem lexicográfica.
# Implementação: sorted(words, key=lambda x: (-len(set(x)), x))[0]
# ---------------------------------------------------------------------------


# Exemplos da docstring
def test_r1_exemplo_docstring_string():
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_docstring_enam_empate_lexicografico():
    # "name", "enam" e "game" têm 4 caracteres únicos; "enam" é lexicograficamente menor
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_docstring_aaaaaaa_vence_por_unicos():
    # "aaaaaaa" tem 1 caractere único; "bb" e "cc" também têm 1 -> desempate lexicográfico
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


# Caminho: escolha pelo maior número de caracteres únicos (não pelo tamanho)
def test_r1_maior_numero_de_unicos_vence_mesmo_sendo_mais_curta():
    # "abc" (3 únicos, len 3) vs "aabbccdd" (4 únicos, len 8)
    assert find_max(["aabbccdd", "abc"]) == "aabbccdd"


def test_r1_palavra_mais_longa_com_menos_unicos_perde():
    # "zzzzzzzzzz" (1 único) perde para "ab" (2 únicos)
    assert find_max(["zzzzzzzzzz", "ab"]) == "ab"


# Valores-limite do critério de contagem de únicos (-len(set(x)))
def test_r1_limite_um_caractere_unico_vs_dois():
    assert find_max(["aa", "ab"]) == "ab"


def test_r1_limite_dois_unicos_vs_tres():
    assert find_max(["aab", "abc"]) == "abc"


def test_r1_limite_diferenca_de_um_unico_entre_palavras_iguais_em_tamanho():
    assert find_max(["abcd", "abce", "abcc"]) == "abcd"


# Desempate lexicográfico (segunda chave: x)
def test_r1_empate_retorna_menor_lexicograficamente_ordem_crescente():
    assert find_max(["bcd", "abc"]) == "abc"


def test_r1_empate_nao_depende_da_ordem_de_entrada():
    assert find_max(["abc", "bcd"]) == "abc"
    assert find_max(["bcd", "abc"]) == "abc"




def test_r1_empate_comparacao_case_sensitive_maiusculas_antes_de_minusculas():
    # 'A' (65) < 'a' (97): ambas com 1 único
    assert find_max(["a", "A"]) == "A"


def test_r1_empate_diferenciacao_maiuscula_contada_como_unico_distinto():
    # "Aa" tem 2 únicos ('A' e 'a'); "ab" também tem 2 -> "Aa" < "ab"
    assert find_max(["ab", "Aa"]) == "Aa"


# Lista com um único elemento
def test_r1_lista_com_um_elemento_retorna_o_proprio():
    assert find_max(["unica"]) == "unica"


def test_r1_lista_com_um_elemento_de_um_caractere():
    assert find_max(["x"]) == "x"


# String vazia como elemento (0 caracteres únicos)
def test_r1_string_vazia_perde_para_qualquer_palavra_nao_vazia():
    assert find_max(["", "a"]) == "a"


def test_r1_string_vazia_sozinha_retorna_vazia():
    assert find_max([""]) == ""


def test_r1_string_vazia_com_varias_palavras_nao_e_escolhida():
    assert find_max(["", "b", "ab"]) == "ab"


# Palavras duplicadas
def test_r1_palavras_duplicadas_retornam_o_valor_repetido():
    assert find_max(["abc", "abc"]) == "abc"


# Caracteres especiais, espaços e números são contados como caracteres
def test_r1_caracteres_nao_alfabeticos_contam_como_unicos():
    # "1!2@" tem 4 únicos; "abcd" tem 4 -> desempate: "1!2@" < "abcd" (dígitos/símbolos < letras)
    assert find_max(["abcd", "1!2@"]) == "1!2@"


def test_r1_espacos_contam_como_caractere_unico():
    # "a b" tem 3 únicos (a, espaço, b); "abc" tem 3 -> " " (32) < "a"? comparação: "a b" < "abc"
    assert find_max(["abc", "a b"]) == "a b"


def test_r1_unicode_contado_por_codepoint():
    # "ção" tem 3 únicos; "aaa" tem 1 -> "ção" vence
    assert find_max(["aaa", "ção"]) == "ção"


# Ordem da lista não afeta o resultado (determinismo)
def test_r1_resultado_independe_da_posicao_do_vencedor():
    assert find_max(["string", "name", "of"]) == "string"
    assert find_max(["of", "name", "string"]) == "string"


# Entradas inválidas: lista vazia -> sorted([])[0] levanta IndexError
def test_r1_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        find_max([])


# Entradas inválidas: tipos não-string
def test_r1_elemento_nao_string_inteiro_levanta_typeerror():
    # set(123) levanta TypeError ao calcular a chave
    with pytest.raises(TypeError):
        find_max([123, "abc"])


def test_r1_elemento_none_levanta_typeerror():
    with pytest.raises(TypeError):
        find_max([None, "abc"])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        find_max(None)


def test_r1_string_isolada_como_entrada_itera_caracteres_e_retorna_caractere():
    # Comportamento atual: sorted("abc") -> lista de caracteres; [0] é o menor caractere
    # key: -len(set(c)) = -1 para todos; desempate pelo próprio caractere -> "a"
    assert find_max("abc") == "a"
