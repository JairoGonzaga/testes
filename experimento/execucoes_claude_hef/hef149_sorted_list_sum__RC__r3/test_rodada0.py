import pytest
from alvo import sorted_list_sum


# R1: remove strings de comprimento ímpar e ordena por comprimento,
# desempatando alfabeticamente (comportamento atual do código).


def test_r1_exemplo_docstring_1():
    # Exemplo da docstring: ["aa", "a", "aaa"] => ["aa"]
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_2():
    # Exemplo da docstring: ["ab", "a", "aaa", "cd"] => ["ab", "cd"]
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia():
    assert sorted_list_sum([]) == []


def test_r1_todos_comprimentos_impares_resulta_vazio():
    assert sorted_list_sum(["a", "abc", "xyz"]) == []


def test_r1_todos_comprimentos_pares_sao_mantidos():
    assert sorted_list_sum(["ab", "cd", "efgh"]) == ["ab", "cd", "efgh"]


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # len("") == 0 é par: o limite inferior do filtro é mantido.
    assert sorted_list_sum(["", "a"]) == [""]


def test_r1_comprimento_zero_e_um_limite_par_impar():
    assert sorted_list_sum(["a", "", "bb"]) == ["", "bb"]


def test_r1_limite_comprimento_um_e_removido():
    assert sorted_list_sum(["a"]) == []


def test_r1_limite_comprimento_dois_e_mantido():
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_limite_comprimento_tres_e_removido():
    assert sorted_list_sum(["abc"]) == []


def test_r1_limite_comprimento_quatro_e_mantido():
    assert sorted_list_sum(["abcd"]) == ["abcd"]


# R2: ordenação ascendente por comprimento.


def test_r2_ordena_por_comprimento_crescente():
    assert sorted_list_sum(["abcdef", "ab", "abcd"]) == ["ab", "abcd", "abcdef"]


def test_r2_ordena_por_comprimento_mesmo_com_entrada_decrescente():
    assert sorted_list_sum(["zzzz", "yy"]) == ["yy", "zzzz"]


def test_r2_comprimentos_distintos_nao_dependem_da_ordem_alfabetica():
    # "zz" (2) deve vir antes de "aaaa" (4) apesar de "a" < "z".
    assert sorted_list_sum(["aaaa", "zz"]) == ["zz", "aaaa"]


# R3: desempate alfabético para comprimentos iguais.


def test_r3_mesmo_comprimento_ordena_alfabeticamente():
    assert sorted_list_sum(["cd", "ab", "ba"]) == ["ab", "ba", "cd"]


def test_r3_mesmo_comprimento_ordem_alfabetica_ja_correta():
    assert sorted_list_sum(["ab", "cd"]) == ["ab", "cd"]


def test_r3_mesmo_comprimento_ordem_alfabetica_invertida():
    assert sorted_list_sum(["dc", "ba"]) == ["ba", "dc"]


def test_r3_desempate_alfabetico_com_maiusculas_antes_de_minusculas():
    # Ordenação lexicográfica padrão: "AB" < "ab" (código ASCII).
    assert sorted_list_sum(["ab", "AB"]) == ["AB", "ab"]


# R4: duplicatas são permitidas e preservadas.


def test_r4_duplicatas_sao_mantidas():
    assert sorted_list_sum(["ab", "ab", "cd"]) == ["ab", "ab", "cd"]


def test_r4_duplicatas_de_comprimento_impar_sao_removidas():
    assert sorted_list_sum(["a", "a", "ab"]) == ["ab"]


def test_r4_duplicatas_identicas_multiplas():
    assert sorted_list_sum(["xx", "xx", "xx"]) == ["xx", "xx", "xx"]


# R5: a lista de entrada é mutada in-place (lst.sort()).


def test_r5_entrada_e_ordenada_in_place():
    entrada = ["cccc", "bb", "aaa", "dd"]
    sorted_list_sum(entrada)
    assert entrada == ["bb", "cccc", "aaa", "dd"][:0] + sorted(
        ["bb", "cccc", "aaa", "dd"]
    )


def test_r5_retorno_e_nova_lista_nao_alias_da_entrada():
    entrada = ["ab", "cd"]
    resultado = sorted_list_sum(entrada)
    assert resultado is not entrada


# R6: entradas com caracteres não ASCII e espaços são tratadas por len().


def test_r6_comprimento_considera_caracteres_unicode():
    # "ção" tem 3 caracteres (ímpar) e deve ser removida; "çã" tem 2 e é mantida.
    assert sorted_list_sum(["ção", "çã"]) == ["çã"]


def test_r6_espacos_contam_no_comprimento():
    assert sorted_list_sum(["a b", "ab"]) == ["ab"]


# R7: entradas inválidas (lista não-string). O código atual não valida tipos.


def test_r7_lista_com_inteiros_levanta_type_error():
    with pytest.raises(TypeError):
        sorted_list_sum([1, 2, 3])


def test_r7_lista_mista_str_e_int_levanta_type_error():
    with pytest.raises(TypeError):
        sorted_list_sum(["ab", 3])


def test_r7_none_como_entrada_levanta_attribute_error():
    with pytest.raises(AttributeError):
        sorted_list_sum(None)


def test_r7_tupla_como_entrada_levanta_attribute_error():
    # tuplas não possuem .sort(), o código depende de list.
    with pytest.raises(AttributeError):
        sorted_list_sum(("ab", "cd"))
