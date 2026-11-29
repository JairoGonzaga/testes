import pytest
from alvo import sorted_list_sum


# ---------------------------------------------------------------------------
# R1 — Remove strings de comprimento ímpar, ordena por comprimento e, em
# empate, em ordem alfabética. Comportamento fixado a partir do código atual.
# ---------------------------------------------------------------------------


def test_r1_exemplo_docstring_um_item_par():
    # ["aa", "a", "aaa"] -> remove "a" e "aaa" (ímpares) -> ["aa"]
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_dois_itens_pares():
    # ["ab", "a", "aaa", "cd"] -> remove "a" e "aaa" -> ["ab", "cd"]
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sorted_list_sum([]) == []


def test_r1_todos_impares_retorna_lista_vazia():
    assert sorted_list_sum(["a", "aaa", "ccccc"]) == []


def test_r1_todos_pares_sao_mantidos():
    assert sorted_list_sum(["aa", "bb", "cccc"]) == ["aa", "bb", "cccc"]


def test_r1_um_unico_item_par():
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_um_unico_item_impar_retorna_vazio():
    assert sorted_list_sum(["abc"]) == []


def test_r1_string_vazia_e_par_e_e_mantida():
    # len("") == 0 é par -> mantida
    assert sorted_list_sum([""]) == [""]


def test_r1_string_vazia_com_outros_pares():
    assert sorted_list_sum(["", "ab"]) == ["", "ab"]


def test_r1_string_vazia_com_impares_retorna_so_vazia():
    assert sorted_list_sum(["", "a", "abc"]) == [""]


def test_r1_limite_comprimento_um_e_impar_removido():
    assert sorted_list_sum(["a"]) == []


def test_r1_limite_comprimento_dois_e_par_mantido():
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_limite_comprimento_tres_e_impar_removido():
    assert sorted_list_sum(["abc"]) == []


def test_r1_limite_comprimento_quatro_e_par_mantido():
    assert sorted_list_sum(["abcd"]) == ["abcd"]


def test_r1_ordenacao_por_comprimento_crescente():
    # Mesmo sem ordem de entrada, ordena por comprimento
    assert sorted_list_sum(["abcdef", "ab", "abcd"]) == ["ab", "abcd", "abcdef"]


def test_r1_ordenacao_por_comprimento_entrada_invertida():
    assert sorted_list_sum(["abcdef", "abcd", "ab"]) == ["ab", "abcd", "abcdef"]


def test_r1_desempate_alfabetico_mesmo_comprimento():
    assert sorted_list_sum(["dd", "bb", "aa", "cc"]) == ["aa", "bb", "cc", "dd"]


def test_r1_desempate_alfabetico_com_comprimentos_diferentes():
    # "zz" (2) vem antes de "aaaa" (4) pelo comprimento, não pela alfabética
    assert sorted_list_sum(["aaaa", "zz"]) == ["zz", "aaaa"]


def test_r1_duplicatas_sao_mantidas():
    assert sorted_list_sum(["aa", "aa", "bb"]) == ["aa", "aa", "bb"]


def test_r1_duplicatas_impares_sao_removidas_todas():
    assert sorted_list_sum(["a", "a", "ab"]) == ["ab"]


def test_r1_ordem_alfabetica_sensivel_a_maiusculas():
    # Ordenação lexicográfica padrão: maiúsculas (ASCII) vêm antes de minúsculas
    assert sorted_list_sum(["bb", "Aa"]) == ["Aa", "bb"]


def test_r1_ordem_com_caracteres_nao_alfabeticos():
    assert sorted_list_sum(["b!", "a1"]) == ["a1", "b!"]


def test_r1_lista_de_entrada_e_mutada_in_place():
    # O código atual chama lst.sort(): a lista original é reordenada.
    entrada = ["bb", "aa", "a"]
    sorted_list_sum(entrada)
    assert entrada == ["a", "aa", "bb"]


def test_r1_lista_de_entrada_mutada_mantem_impares_na_original():
    entrada = ["cc", "a", "aa"]
    resultado = sorted_list_sum(entrada)
    assert resultado == ["aa", "cc"]
    # Originais ordenadas por lst.sort(), sem remoção de elementos
    assert entrada == ["a", "aa", "cc"]


def test_r1_retorno_e_uma_nova_lista():
    entrada = ["aa", "bb"]
    resultado = sorted_list_sum(entrada)
    assert resultado is not entrada


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(sorted_list_sum(["aa"]), list)


def test_r1_elementos_retornados_sao_strings():
    resultado = sorted_list_sum(["aa", "bbbb"])
    assert all(isinstance(x, str) for x in resultado)


def test_r1_lista_grande_mista():
    entrada = ["abcde", "ab", "xyz", "abcd", "qq", "m", "zzzz", "aa"]
    # Pares: "ab", "abcd", "qq", "zzzz", "aa"
    # Ordenado por (len, alfabética): "aa", "ab", "qq", "abcd", "zzzz"
    assert sorted_list_sum(entrada) == ["aa", "ab", "qq", "abcd", "zzzz"]


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) — comportamento atual diante de tipos não suportados
# ---------------------------------------------------------------------------


def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        sorted_list_sum(None)


def test_r1_lista_com_inteiro_levanta_type_error():
    # lst.sort() com mistura de tipos não comparáveis ou len(int) falha
    with pytest.raises(TypeError):
        sorted_list_sum([1, 2])


def test_r1_lista_com_mistura_str_e_int_levanta_type_error():
    with pytest.raises(TypeError):
        sorted_list_sum(["aa", 3])


def test_r1_string_como_entrada_iteraveis_de_caracteres():
    # Uma string é iterável; cada caractere (len 1, ímpar) é removido -> []
    assert sorted_list_sum("abc") == []


def test_r1_tupla_como_entrada_levanta_attribute_error():
    # tuplas não têm .sort()
    with pytest.raises(AttributeError):
        sorted_list_sum(("aa", "bb"))
