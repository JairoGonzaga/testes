import pytest
from alvo import find_max


# ---------------------------------------------------------------------------
# R1 — Retorna a palavra com maior número de caracteres únicos (set(x)).
# Em empate, retorna a primeira em ordem lexicográfica (x).
# ---------------------------------------------------------------------------

# Exemplos da docstring (R1)

def test_r1_exemplo_docstring_string_vence_por_mais_caracteres_unicos():
    # "string" tem 6 caracteres únicos; "name" e "of" têm menos.
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_docstring_empate_retorna_lexicograficamente_menor():
    # "name", "enam" e "game" têm todos 4 caracteres únicos.
    # Ordem lexicográfica: "enam" < "game" < "name".
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_docstring_repeticoes_nao_contam_como_unicos():
    # "aaaaaaa" tem apenas 1 caractere único, mas é a única com maior contagem
    # frente a "bb" e "cc" (também 1 único cada); empate -> lexicograficamente
    # "aaaaaaa" < "bb" < "cc".
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


# Caminho de maior contagem de caracteres únicos (R1)

def test_r1_maior_contagem_unicos_vence_mesmo_com_mais_repeticoes():
    # "abc" tem 3 únicos; "aaaaaaaaaaaa" tem 1, apesar de ter mais caracteres.
    assert find_max(["aaaaaaaaaaaa", "abc"]) == "abc"


def test_r1_maior_contagem_unicos_vence_independente_da_posicao():
    assert find_max(["ab", "xyz", "q"]) == "xyz"
    assert find_max(["q", "ab", "xyz"]) == "xyz"


def test_r1_maior_contagem_unicos_com_palavra_longa_repetitiva_perdendo():
    assert find_max(["zzzzzzzzzz", "ab", "cd"]) == "ab"


# Empate na contagem de únicos -> desempate lexicográfico (R1)

def test_r1_empate_retorna_menor_lexicograficamente_entre_duas():
    assert find_max(["ba", "ab"]) == "ab"


def test_r1_empate_retorna_menor_lexicograficamente_entre_tres():
    assert find_max(["cab", "bca", "abc"]) == "abc"


def test_r1_empate_considera_ordem_ascii_maiusculas_antes_de_minusculas():
    # 'A' (65) < 'a' (97): "Abc" vem antes de "abc" lexicograficamente.
    assert find_max(["abc", "Abc"]) == "Abc"


def test_r1_empate_com_palavras_de_tamanhos_diferentes_compara_por_prefixo():
    # "ab" é prefixo de "abc"; ambos têm 2 únicos? "ab"=2, "abc"=3 -> não empate.
    # Caso de empate com prefixo: "ab" (2) e "ba" (2): "ab" < "ba".
    assert find_max(["ba", "ab", "b"]) == "ab"


def test_r1_empate_palavra_igual_repetida_retorna_essa_palavra():
    assert find_max(["abc", "abc"]) == "abc"


# Valores-limite de tamanho de lista (R1)

def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert find_max(["solo"]) == "solo"


def test_r1_lista_com_um_elemento_vazio_retorna_string_vazia():
    assert find_max([""]) == ""


def test_r1_lista_com_dois_elementos_menor_contagem_primeiro():
    assert find_max(["a", "bc"]) == "bc"


def test_r1_lista_com_dois_elementos_menor_contagem_segundo():
    assert find_max(["bc", "a"]) == "bc"


# Valores-limite de contagem de caracteres únicos (R1)

def test_r1_palavra_sem_caracteres_retorna_vazia_quando_outras_tem_zero():
    # set("") tem 0 elementos; qualquer palavra não vazia tem >= 1.
    assert find_max(["", "a"]) == "a"


def test_r1_todas_vazias_retorna_string_vazia():
    assert find_max(["", ""]) == ""


def test_r1_um_unico_caractere_contra_dois_unicos():
    assert find_max(["a", "ab"]) == "ab"


def test_r1_um_unico_caractere_empatado_com_mesma_letra_repetida():
    assert find_max(["aa", "a"]) == "a"


# Caracteres especiais e não ASCII (R1)



def test_r1_caracteres_unicode_contam_como_unicos():
    assert find_max(["ção", "aaa"]) == "ção"


def test_r1_espacos_contam_como_caracteres():
    # "a b" tem 3 únicos (a, espaço, b); "ab" tem 2.
    assert find_max(["ab", "a b"]) == "a b"


def test_r1_maiusculas_e_minusculas_sao_distintas():
    # "aA" tem 2 únicos; "aa" tem 1.
    assert find_max(["aa", "aA"]) == "aA"


# Entradas inválidas / bordas de tipo (R1 — comportamento atual)

def test_r1_lista_vazia_levanta_index_error():
    # sorted([]) -> [] e [][0] levanta IndexError.
    with pytest.raises(IndexError):
        find_max([])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        find_max(None)


def test_r1_elemento_nao_string_levanta_type_error():
    # set(123) levanta TypeError ao calcular a chave de ordenação.
    with pytest.raises(TypeError):
        find_max([123, "abc"])


def test_r1_lista_de_inteiros_levanta_type_error():
    with pytest.raises(TypeError):
        find_max([1, 2, 3])


# Não-mutação da entrada (R1)

def test_r1_lista_original_nao_e_modificada():
    entrada = ["name", "of", "string"]
    copia = list(entrada)
    find_max(entrada)
    assert entrada == copia


# Tuplas são iteráveis, mas sorted retorna lista: comportamento atual aceita (R1)

def test_r1_aceita_tupla_de_strings_como_iteravel():
    assert find_max(("name", "of", "string")) == "string"
