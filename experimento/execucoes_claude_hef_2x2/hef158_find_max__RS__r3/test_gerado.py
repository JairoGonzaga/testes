import pytest
from alvo import find_max


# R1 — Retorna a palavra com o maior número de caracteres únicos.

def test_r1_exemplo_string_vence_por_mais_caracteres_unicos():
    # "string" tem 6 caracteres únicos; "name" e "of" têm menos.
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_empate_resolvido_por_ordem_lexicografica():
    # "name", "enam" e "game" têm todos 4 caracteres únicos; "enam" é o menor lexicograficamente.
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_palavra_repetida_perde_para_mais_diversa():
    # "aaaaaaa" tem apenas 1 caractere único, mas as outras também têm 1 — empate, "aaaaaaa" é menor.
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


# R1 — Maior número de caracteres únicos (não de caracteres totais).

def test_r1_conta_unicos_nao_comprimento():
    # "abcabcabc" tem 9 caracteres mas só 3 únicos; "xyzw" tem 4 únicos.
    assert find_max(["abcabcabc", "xyzw"]) == "xyzw"


def test_r1_palavra_mais_longa_com_poucos_unicos_perde():
    assert find_max(["aaaaaaaaaa", "ab"]) == "ab"


def test_r1_vence_a_com_mais_unicos_mesmo_sendo_menor():
    assert find_max(["abcdefg", "zzzzzzzzzzzzzzzzzzzzzzz"]) == "abcdefg"


# R1 — Desempate por ordem lexicográfica (x em ordem crescente).

def test_r1_desempate_lexicografico_escolhe_menor_string():
    assert find_max(["bca", "abc", "cab"]) == "abc"


def test_r1_desempate_lexicografico_considera_prefixo():
    # Mesmo número de únicos (2); "ab" < "abb"? Ambas têm 2 únicos: "ab" e "abb".
    assert find_max(["abb", "ab"]) == "ab"


def test_r1_desempate_lexicografico_maiusculas_antes_de_minusculas():
    # Em ordem ASCII, letras maiúsculas (65-90) vêm antes das minúsculas (97-122).
    assert find_max(["b", "A"]) == "A"


def test_r1_desempate_lexicografico_com_caracteres_iguais_mas_ordem_diferente():
    assert find_max(["ba", "ab"]) == "ab"


# R1 — Valores-limite do número de caracteres únicos.

def test_r1_limite_um_unico_caractere_vs_dois():
    assert find_max(["a", "ab"]) == "ab"


def test_r1_limite_dois_unicos_iguais_resolvido_lexicograficamente():
    assert find_max(["ba", "cb"]) == "ba"


def test_r1_limite_todas_com_um_unico_retorna_menor_lexicografica():
    assert find_max(["zz", "yy", "xx"]) == "xx"


# R1 — Lista com um único elemento.

def test_r1_lista_com_um_elemento_retorna_o_proprio():
    assert find_max(["hello"]) == "hello"


def test_r1_lista_com_um_elemento_de_um_caractere():
    assert find_max(["a"]) == "a"


# R1 — Strings vazias (limite do comprimento).

def test_r1_string_vazia_tem_zero_unicos_e_perde_para_qualquer_outra():
    assert find_max(["", "a"]) == "a"


def test_r1_string_vazia_sozinha_retorna_vazia():
    assert find_max([""]) == ""


def test_r1_string_vazia_com_outras_de_zero_unicos_empate():
    # Apenas strings vazias: todas têm 0 únicos, desempate lexicográfico.
    assert find_max(["", ""]) == ""


# R1 — Entradas com caracteres especiais e não ASCII.

def test_r1_caracteres_especiais_contam_como_unicos():
    assert find_max(["!@#", "abc"]) == "!@#"


def test_r1_espacos_contam_como_caracteres():
    # "a b" tem 3 únicos ('a', ' ', 'b'); "ab" tem 2.
    assert find_max(["ab", "a b"]) == "a b"


def test_r1_caracteres_unicode_nao_ascii():
    assert find_max(["aé", "ab"]) == "aé"


# R1 — Lista vazia (entrada inválida tratada pelo código: sorted() vazio causa IndexError).

def test_r1_lista_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        find_max([])


# R1 — Duplicatas na lista.

def test_r1_duplicatas_nao_alteram_resultado():
    assert find_max(["abc", "abc", "a"]) == "abc"


def test_r1_lista_inteiramente_duplicada():
    assert find_max(["xy", "xy", "xy"]) == "xy"


# R1 — Ordem de entrada não influencia o resultado.

def test_r1_resultado_independe_da_ordem_da_lista():
    assert find_max(["string", "name", "of"]) == find_max(["of", "string", "name"]) == "string"


def test_r1_resultado_independe_da_ordem_no_desempate():
    assert find_max(["game", "name", "enam"]) == find_max(["enam", "game", "name"]) == "enam"


# R1 — Não modifica a lista original (sorted cria nova lista).

def test_r1_nao_modifica_lista_de_entrada():
    entrada = ["name", "of", "string"]
    copia = list(entrada)
    find_max(entrada)
    assert entrada == copia
