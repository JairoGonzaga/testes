import pytest
from alvo import sorted_list_sum


# R1 - Remove strings de comprimento ímpar e ordena por comprimento,
#      com desempate alfabético (comportamento atual do código).


def test_r1_exemplo_docstring_um_resultado():
    # list_sort(["aa", "a", "aaa"]) => ["aa"]
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_dois_resultados():
    # list_sort(["ab", "a", "aaa", "cd"]) => ["ab", "cd"]
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sorted_list_sum([]) == []


def test_r1_todas_strings_impares_retorna_vazia():
    assert sorted_list_sum(["a", "abc", "xyzuvw"[:5]]) == []


def test_r1_todas_strings_pares_mantidas():
    assert sorted_list_sum(["ab", "cd", "ef"]) == ["ab", "cd", "ef"]


def test_r1_ordena_por_comprimento_crescente():
    assert sorted_list_sum(["abcd", "ab", "abcdef"]) == ["ab", "abcd", "abcdef"]


def test_r1_desempate_alfabetico_mesmo_comprimento():
    assert sorted_list_sum(["dd", "bb", "cc", "aa"]) == ["aa", "bb", "cc", "dd"]


def test_r1_duplicatas_sao_preservadas():
    assert sorted_list_sum(["aa", "aa", "bb"]) == ["aa", "aa", "bb"]


def test_r1_duplicatas_impares_removidas_todas():
    assert sorted_list_sum(["a", "a", "aa"]) == ["aa"]


def test_r1_nao_modifica_ordem_por_completo_mas_resultado_correto():
    entrada = ["abcd", "ef", "gh", "ijklmn"]
    assert sorted_list_sum(entrada) == ["ef", "gh", "abcd", "ijklmn"]


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # Limite: len == 0 é par, portanto mantida.
    assert sorted_list_sum(["", "a"]) == [""]


def test_r1_string_vazia_com_outras_pares_ordenada_primeiro():
    assert sorted_list_sum(["ab", "", "abcd"]) == ["", "ab", "abcd"]


# R1 - Valores-limite do critério de paridade (len % 2 == 0).


def test_r1_limite_comprimento_1_impar_removido():
    assert sorted_list_sum(["a"]) == []


def test_r1_limite_comprimento_2_par_mantido():
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_limite_comprimento_3_impar_removido():
    assert sorted_list_sum(["abc"]) == []


def test_r1_limite_comprimento_4_par_mantido():
    assert sorted_list_sum(["abcd"]) == ["abcd"]


def test_r1_fronteira_par_impar_misturados():
    entrada = ["a", "ab", "abc", "abcd", "abcde"]
    assert sorted_list_sum(entrada) == ["ab", "abcd"]


# R1 - Entradas com caracteres especiais e unicode (strings válidas).


def test_r1_strings_com_espacos_contam_no_comprimento():
    # "a b" tem comprimento 3 (ímpar) -> removida; "ab " tem 3 -> removida; "  " tem 2 -> mantida
    assert sorted_list_sum(["a b", "  ", "ab "]) == ["  "]


def test_r1_ordenacao_alfabetica_sensivel_a_maiusculas():
    # Ordenação lexicográfica: maiúsculas (65-90) antes de minúsculas (97-122)
    assert sorted_list_sum(["bb", "BB", "aa"]) == ["BB", "aa", "bb"]


def test_r1_unicode_comprimento_por_codepoint():
    # "éé" tem len 2 (par) -> mantida; "ñ" tem len 1 -> removida
    assert sorted_list_sum(["éé", "ñ"]) == ["éé"]


# Entradas inválidas (comportamento atual: não tratadas explicitamente).


def test_r1_entrada_nao_lista_tupla_levanta_erro():
    # lst.sort() não existe em tuplas -> AttributeError
    with pytest.raises(AttributeError):
        sorted_list_sum(("aa", "bb"))


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(AttributeError):
        sorted_list_sum(None)


def test_r1_elemento_numerico_levanta_erro():
    # len(int) -> TypeError; a lista é ordenada antes, então int+str pode falhar em sort()
    with pytest.raises(TypeError):
        sorted_list_sum(["aa", 12])
