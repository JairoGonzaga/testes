import pytest
from alvo import find_max


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_string_com_mais_caracteres_unicos():
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_exemplo_docstring_empate_retorna_primeira_ordem_lexicografica():
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_exemplo_docstring_palavra_com_repeticoes_perde_para_mais_unicos():
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


# ---------------------------------------------------------------------------
# R1 - Critério principal: maior número de caracteres únicos (-len(set(x)))
# ---------------------------------------------------------------------------

def test_r1_maximo_de_caracteres_unicos_vence_mesmo_sendo_mais_longa():
    # "abcd" tem 4 únicos; "aaaaaaaaaa" (10 chars) tem apenas 1
    assert find_max(["aaaaaaaaaa", "abcd"]) == "abcd"


def test_r1_maximo_de_caracteres_unicos_vence_mesmo_sendo_lexicograficamente_maior():
    # "z" é lexicograficamente maior, mas "ab" tem 2 únicos vs 1
    assert find_max(["z", "ab"]) == "ab"


def test_r1_palavra_com_mais_unicos_vence_palavra_mais_curta_com_menos_unicos():
    assert find_max(["abc", "ab"]) == "abc"


def test_r1_contagem_considera_caracteres_distintos_nao_tamanho():
    # "aabbcc" tem 3 únicos, "abcde" tem 5 únicos
    assert find_max(["aabbcc", "abcde"]) == "abcde"


# ---------------------------------------------------------------------------
# R1 - Desempate: ordem lexicográfica crescente (x como segunda chave)
# ---------------------------------------------------------------------------

def test_r1_empate_retorna_menor_lexicograficamente_entre_duas():
    assert find_max(["b", "a"]) == "a"


def test_r1_empate_retorna_menor_lexicograficamente_entre_varias():
    # Todas com 3 caracteres únicos
    assert find_max(["xyz", "abc", "mno"]) == "abc"


def test_r1_empate_ordem_independe_da_posicao_na_lista():
    assert find_max(["abc", "xyz"]) == "abc"
    assert find_max(["xyz", "abc"]) == "abc"


def test_r1_empate_compara_strings_caractere_a_caractere():
    # "ab" < "ba": mesmo número de únicos (2)
    assert find_max(["ba", "ab"]) == "ab"


def test_r1_empate_prefixo_menor_vence():
    # "ab" é prefixo de "abc"; ambos têm 2 únicos? "abc" tem 3 -> ajustar:
    # usar "aa" e "aab": ambos com 2 únicos, "aa" < "aab"
    assert find_max(["aab", "aa"]) == "aa"


def test_r1_empate_diferenciacao_maiusculas_minusculas_ascii():
    # Em ASCII, maiúsculas (65-90) vêm antes de minúsculas (97-122)
    assert find_max(["b", "A"]) == "A"


def test_r1_empate_comparacao_ascii_com_digitos_e_letras():
    # '1' (49) < 'a' (97)
    assert find_max(["a", "1"]) == "1"


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho da lista
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    assert find_max(["unica"]) == "unica"


def test_r1_lista_com_dois_elementos_iguais_retorna_um_deles():
    assert find_max(["abc", "abc"]) == "abc"


# ---------------------------------------------------------------------------
# R1 - Valores-limite de conteúdo das strings
# ---------------------------------------------------------------------------

def test_r1_string_vazia_tem_zero_unicos_e_perde_para_qualquer_nao_vazia():
    assert find_max(["", "a"]) == "a"


def test_r1_lista_com_apenas_strings_vazias_retorna_string_vazia():
    assert find_max(["", ""]) == ""


def test_r1_string_vazia_so_vence_se_for_unica_opcao():
    assert find_max(["", ""]) == ""


def test_r1_um_caractere_contra_um_caractere_empate_lexicografico():
    assert find_max(["c", "a", "b"]) == "a"


def test_r1_string_com_todos_caracteres_iguais_vs_string_com_dois_unicos():
    assert find_max(["zzzzzz", "ab"]) == "ab"


def test_r1_caracteres_especiais_e_espacos_contam_como_unicos():
    # "a b" tem 3 únicos ('a', ' ', 'b'); "abc" tem 3 -> empate, "a b" < "abc"
    assert find_max(["abc", "a b"]) == "a b"


def test_r1_caracteres_unicode_sao_contados_como_unicos():
    # "áéí" tem 3 únicos, "abc" tem 3 -> empate; "abc" < "áéí" em ordem de codepoint
    assert find_max(["áéí", "abc"]) == "abc"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: propagação de erro)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_indexerror():
    # sorted([]) -> [] ; [][0] -> IndexError
    with pytest.raises(IndexError):
        find_max([])


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        find_max(None)


def test_r1_elemento_nao_string_levanta_typeerror():
    # set(123) -> TypeError dentro da chave de ordenação
    with pytest.raises(TypeError):
        find_max([123, "abc"])


def test_r1_lista_mista_de_tipos_comparaveis_falha_na_chave():
    with pytest.raises(TypeError):
        find_max(["abc", None])
