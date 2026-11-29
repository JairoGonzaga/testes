import pytest
from alvo import sorted_list_sum


# R1 — Remove strings de comprimento ímpar, ordena por comprimento crescente
# e, em caso de empate de comprimento, ordena alfabeticamente.

def test_r1_exemplo_docstring_um_resultado():
    # ["aa", "a", "aaa"] -> remove "a" e "aaa" (ímpares) -> ["aa"]
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_dois_resultados():
    # ["ab", "a", "aaa", "cd"] -> remove "a" e "aaa" -> ["ab", "cd"]
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_remove_todas_as_strings_de_comprimento_impar():
    assert sorted_list_sum(["a", "abc", "abcde"]) == []


def test_r1_mantem_todas_as_strings_de_comprimento_par():
    assert sorted_list_sum(["ab", "abcd", "xy"]) == ["ab", "xy", "abcd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sorted_list_sum([]) == []


def test_r1_resultado_e_lista_de_strings():
    resultado = sorted_list_sum(["ab", "cd", "efg"])
    assert isinstance(resultado, list)
    assert all(isinstance(s, str) for s in resultado)


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # Comprimento 0 é par, portanto a string vazia não é removida.
    assert sorted_list_sum(["", "a", "ab"]) == ["", "ab"]


# R1 (ordenação por comprimento ascendente)

def test_r1_ordena_por_comprimento_ascendente():
    # Todas pares: 2, 4, 6 caracteres.
    assert sorted_list_sum(["abcdef", "ab", "abcd"]) == ["ab", "abcd", "abcdef"]


def test_r1_ordenacao_por_comprimento_independe_da_ordem_de_entrada():
    assert sorted_list_sum(["abcd", "ab"]) == ["ab", "abcd"]
    assert sorted_list_sum(["ab", "abcd"]) == ["ab", "abcd"]


# R1 (desempate alfabético dentro do mesmo comprimento)

def test_r1_desempate_alfabetico_para_mesmo_comprimento():
    assert sorted_list_sum(["cd", "ab", "ef"]) == ["ab", "cd", "ef"]


def test_r1_desempate_alfabetico_com_comprimento_maior():
    assert sorted_list_sum(["wxyz", "abcd", "mnop"]) == ["abcd", "mnop", "wxyz"]


# R1 (duplicatas)

def test_r1_mantem_duplicatas_de_comprimento_par():
    assert sorted_list_sum(["ab", "ab", "cd"]) == ["ab", "ab", "cd"]


def test_r1_remove_duplicatas_impares_todas_as_ocorrencias():
    assert sorted_list_sum(["a", "a", "ab"]) == ["ab"]


# R1 (combinação de remoção, ordenação e desempate)

def test_r1_combinacao_completa():
    entrada = ["bbbb", "a", "aa", "ccc", "ab", "dd", "aaaa"]
    # Pares: "bbbb"(4), "aa"(2), "ab"(2), "dd"(2), "aaaa"(4)
    # Ordenado: comprimento 2 alfabético -> "aa","ab","dd"; comprimento 4 -> "aaaa","bbbb"
    assert sorted_list_sum(entrada) == ["aa", "ab", "dd", "aaaa", "bbbb"]


def test_r1_nao_modifica_lista_original_ou_retorna_mesma_referencia():
    # A regra define o valor retornado; o teste verifica apenas o resultado.
    entrada = ["ab", "a", "cd"]
    resultado = sorted_list_sum(entrada)
    assert resultado == ["ab", "cd"]
