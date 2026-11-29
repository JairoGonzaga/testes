import pytest
from alvo import sorted_list_sum


# ---------------------------------------------------------------------------
# R1 - Remove strings de comprimento ímpar e ordena por comprimento,
#      com desempate alfabético (comportamento atual do código).
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    # assert list_sort(["aa", "a", "aaa"]) => ["aa"]
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_2():
    # assert list_sort(["ab", "a", "aaa", "cd"]) => ["ab", "cd"]
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sorted_list_sum([]) == []


def test_r1_todas_ímpares_retorna_lista_vazia():
    assert sorted_list_sum(["a", "abc", "abcde"]) == []


def test_r1_todas_pares_mantidas():
    assert sorted_list_sum(["ab", "abcd", "abcdef"]) == ["ab", "abcd", "abcdef"]


def test_r1_unico_elemento_par_mantido():
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_unico_elemento_impar_removido():
    assert sorted_list_sum(["abc"]) == []


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # len("") == 0, que é par: o código mantém a string vazia.
    assert sorted_list_sum([""]) == [""]


def test_r1_mistura_pares_e_impares_remove_impares():
    assert sorted_list_sum(["a", "bb", "ccc", "dddd", "eeeee"]) == ["bb", "dddd"]


# ---------------------------------------------------------------------------
# R2 - Ordenação ascendente por comprimento.
# ---------------------------------------------------------------------------

def test_r2_ordena_por_comprimento_ascendente():
    assert sorted_list_sum(["abcdef", "ab", "abcd"]) == ["ab", "abcd", "abcdef"]


def test_r2_ordem_de_entrada_invertida_produz_mesma_saida_ordenada():
    assert sorted_list_sum(["abcd", "ab"]) == ["ab", "abcd"]
    assert sorted_list_sum(["ab", "abcd"]) == ["ab", "abcd"]


def test_r2_comprimentos_distintos_em_ordem_crescente_preservada():
    assert sorted_list_sum(["ab", "abcd", "abcdef", "abcdefgh"]) == [
        "ab", "abcd", "abcdef", "abcdefgh"
    ]


# ---------------------------------------------------------------------------
# R3 - Desempate alfabético para strings de mesmo comprimento.
# ---------------------------------------------------------------------------

def test_r3_mesmo_comprimento_ordem_alfabetica():
    assert sorted_list_sum(["dd", "bb", "cc", "aa"]) == ["aa", "bb", "cc", "dd"]


def test_r3_mesmo_comprimento_ja_ordenado_permanece():
    assert sorted_list_sum(["ab", "cd", "ef"]) == ["ab", "cd", "ef"]


def test_r3_mesmo_comprimento_maiusculas_antes_de_minusculas():
    # Ordenação lexicográfica padrão: 'A' (65) < 'a' (97).
    assert sorted_list_sum(["ba", "AB", "ab"]) == ["AB", "ab", "ba"]


def test_r3_desempate_combinado_com_comprimentos_diferentes():
    assert sorted_list_sum(["bb", "aaaa", "ab", "aa"]) == ["aa", "ab", "bb", "aaaa"]


# ---------------------------------------------------------------------------
# R4 - Duplicatas são permitidas e preservadas.
# ---------------------------------------------------------------------------

def test_r4_duplicatas_sao_mantidas():
    assert sorted_list_sum(["aa", "aa", "aa"]) == ["aa", "aa", "aa"]


def test_r4_duplicatas_de_comprimentos_diferentes():
    assert sorted_list_sum(["abcd", "ab", "abcd", "ab"]) == ["ab", "ab", "abcd", "abcd"]


def test_r4_duplicatas_impares_sao_removidas_todas():
    assert sorted_list_sum(["a", "a", "a"]) == []


# ---------------------------------------------------------------------------
# R5 - A lista de entrada é ordenada in-place (efeito colateral atual).
# ---------------------------------------------------------------------------

def test_r5_lista_original_e_ordenada_in_place():
    entrada = ["dd", "bb", "a", "cc"]
    sorted_list_sum(entrada)
    assert entrada == ["a", "bb", "cc", "dd"]


def test_r5_lista_original_vazia_permanece_vazia():
    entrada = []
    assert sorted_list_sum(entrada) == []
    assert entrada == []


def test_r5_lista_original_nao_e_removida_de_elementos_impares():
    # O código ordena a entrada mas não remove os ímpares dela.
    entrada = ["a", "bb"]
    sorted_list_sum(entrada)
    assert entrada == ["a", "bb"]


def test_r5_retorno_e_nova_lista_independente_da_entrada():
    entrada = ["bb", "aa"]
    resultado = sorted_list_sum(entrada)
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# Caminhos e valores-limite do laço/if (len % 2 == 0 vs != 0).
# ---------------------------------------------------------------------------

def test_limite_comprimento_zero_par_mantido():
    assert sorted_list_sum([""]) == [""]


def test_limite_comprimento_um_impar_removido():
    assert sorted_list_sum(["x"]) == []


def test_limite_comprimento_dois_par_mantido():
    assert sorted_list_sum(["xy"]) == ["xy"]


def test_limite_comprimento_tres_impar_removido():
    assert sorted_list_sum(["xyz"]) == []


def test_limite_comprimento_quatro_par_mantido():
    assert sorted_list_sum(["wxyz"]) == ["wxyz"]


def test_limite_mistura_vazia_e_impar():
    assert sorted_list_sum(["", "a"]) == [""]


# ---------------------------------------------------------------------------
# Entradas inválidas: o código não valida tipos; documenta o comportamento.
# ---------------------------------------------------------------------------

def test_invalido_lista_de_inteiros_levanta_typeerror():
    # lst.sort() com ints funciona, mas len(int) falha.
    with pytest.raises(TypeError):
        sorted_list_sum([1, 22, 333])


def test_invalido_none_levanta_attributeerror():
    with pytest.raises(AttributeError):
        sorted_list_sum(None)


def test_invalido_string_nao_lista_levanta_attributeerror():
    # str não possui .sort().
    with pytest.raises(AttributeError):
        sorted_list_sum("abcd")


def test_invalido_mistura_str_e_int_levanta_typeerror():
    with pytest.raises(TypeError):
        sorted_list_sum(["ab", 12])
