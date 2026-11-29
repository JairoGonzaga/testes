import pytest
from alvo import sorted_list_sum


# ---------------------------------------------------------------------------
# R1 - Remove strings de comprimento ímpar, ordena por comprimento (crescente)
# e, em caso de empate de comprimento, em ordem alfabética.
# ---------------------------------------------------------------------------


def test_r1_exemplo_docstring_1():
    # Exemplo 1 da docstring: "a" e "aaa" (ímpares) são removidos.
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_2():
    # Exemplo 2 da docstring: "a" e "aaa" são removidos; "ab" e "cd" permanecem.
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho em que o laço não adiciona nada.
    assert sorted_list_sum([]) == []


def test_r1_todas_strings_impares_retorna_vazio():
    # Todas as strings têm comprimento ímpar: nenhuma é mantida.
    assert sorted_list_sum(["a", "aaa", "abcde"]) == []


def test_r1_todas_strings_pares_sao_mantidas():
    # Todas as strings têm comprimento par: nenhuma é removida.
    assert sorted_list_sum(["ab", "abcd", "abcdef"]) == ["ab", "abcd", "abcdef"]


# --- Valores-limite de comprimento (ímpar/par, 0 e 1) ----------------------


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # len("") == 0 é par: a string vazia é mantida.
    assert sorted_list_sum([""]) == [""]


def test_r1_string_de_comprimento_um_e_removida():
    # len == 1 é ímpar: removida.
    assert sorted_list_sum(["a"]) == []


def test_r1_string_de_comprimento_dois_e_mantida():
    # len == 2 é o menor par positivo: mantida.
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_fronteira_par_impar_em_comprimentos_consecutivos():
    # Comprimentos 2 (par, mantido) e 3 (ímpar, removido) lado a lado.
    assert sorted_list_sum(["abc", "ab"]) == ["ab"]


# --- Ordenação por comprimento ----------------------------------------------


def test_r1_ordena_por_comprimento_crescente():
    # Ordem crescente de comprimento entre strings pares.
    assert sorted_list_sum(["abcdef", "ab", "abcd"]) == ["ab", "abcd", "abcdef"]


def test_r1_ordena_por_comprimento_mesmo_com_ordem_alfabetica_contraria():
    # "zz" (len 2) deve vir antes de "aaaa" (len 4), apesar de "aaaa" ser alfabeticamente menor.
    assert sorted_list_sum(["aaaa", "zz"]) == ["zz", "aaaa"]


# --- Desempate alfabético ----------------------------------------------------


def test_r1_mesmo_comprimento_ordena_alfabeticamente():
    # Mesmo comprimento (2): ordem alfabética.
    assert sorted_list_sum(["cd", "ab", "ba"]) == ["ab", "ba", "cd"]


def test_r1_desempate_alfabetico_so_vale_dentro_do_mesmo_comprimento():
    # Comprimentos diferentes prevalecem sobre a ordem alfabética.
    assert sorted_list_sum(["bb", "aaaa", "ca"]) == ["ca", "bb", "aaaa"]


# --- Duplicatas --------------------------------------------------------------


def test_r1_mantem_duplicatas():
    # A lista pode conter duplicatas, que devem ser preservadas.
    assert sorted_list_sum(["ab", "cd", "ab"]) == ["ab", "ab", "cd"]


def test_r1_duplicatas_de_strings_impares_sao_todas_removidas():
    assert sorted_list_sum(["a", "a", "ab"]) == ["ab"]


# --- Efeito colateral sobre a entrada ---------------------------------------


def test_r1_ordena_in_place_a_lista_de_entrada():
    # O código atual chama lst.sort(), portanto a entrada é ordenada in-place
    # (comportamento atual fixado pela regressão).
    entrada = ["cd", "ab", "a"]
    sorted_list_sum(entrada)
    assert entrada == ["a", "ab", "cd"]


def test_r1_nao_altera_quantidade_de_elementos_da_entrada_alem_da_ordenacao():
    entrada = ["ab", "a", "aaa", "cd"]
    sorted_list_sum(entrada)
    assert len(entrada) == 4


# --- Entradas inválidas (comportamento atual) -------------------------------


def test_r1_entrada_nao_lista_levanta_erro():
    # Não é lista: lst.sort() não existe para str/int -> AttributeError.
    with pytest.raises(AttributeError):
        sorted_list_sum("ab")


def test_r1_none_levanta_erro():
    with pytest.raises(AttributeError):
        sorted_list_sum(None)


def test_r1_elementos_nao_string_levantam_erro_no_sort():
    # Lista de inteiros: lst.sort() funciona, mas len(int) levanta TypeError.
    with pytest.raises(TypeError):
        sorted_list_sum([1, 2, 3])


def test_r1_mistura_string_e_inteiro_levanta_erro():
    # lst.sort() com tipos mistos levanta TypeError.
    with pytest.raises(TypeError):
        sorted_list_sum(["ab", 3])
