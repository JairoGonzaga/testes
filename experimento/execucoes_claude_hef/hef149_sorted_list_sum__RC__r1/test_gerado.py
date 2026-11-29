import pytest
from alvo import sorted_list_sum


# ---------------------------------------------------------------------------
# R1 — Remove strings de comprimento ímpar, ordena por comprimento e,
#      em empate, alfabeticamente. Preserva duplicatas.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_2():
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sorted_list_sum([]) == []


def test_r1_todas_strings_impares_retorna_vazia():
    assert sorted_list_sum(["a", "aaa", "ccccc"]) == []


def test_r1_todas_strings_pares_sao_mantidas():
    assert sorted_list_sum(["aa", "bbbb", "cc"]) == ["aa", "cc", "bbbb"]


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # len("") == 0 é par; deve ser mantida e aparecer primeiro na ordenação.
    assert sorted_list_sum(["", "a", "bb"]) == ["", "bb"]


def test_r1_apenas_string_vazia():
    assert sorted_list_sum([""]) == [""]


def test_r1_lista_com_um_elemento_par():
    assert sorted_list_sum(["ab"]) == ["ab"]


def test_r1_lista_com_um_elemento_impar():
    assert sorted_list_sum(["abc"]) == []


def test_r1_ordenacao_alfabetica_em_empate_de_comprimento():
    assert sorted_list_sum(["dd", "bb", "cc", "aa"]) == ["aa", "bb", "cc", "dd"]


def test_r1_ordenacao_por_comprimento_crescente():
    assert sorted_list_sum(["abcd", "ab", "abcdef"]) == ["ab", "abcd", "abcdef"]


def test_r1_ordenacao_mista_comprimento_e_alfabetica():
    entrada = ["zz", "abcd", "bb", "xxxxxx", "aa", "yyyy"]
    assert sorted_list_sum(entrada) == ["aa", "bb", "zz", "abcd", "yyyy", "xxxxxx"]


def test_r1_preserva_duplicatas():
    assert sorted_list_sum(["aa", "aa", "bb"]) == ["aa", "aa", "bb"]


def test_r1_duplicatas_com_impares_removidos():
    assert sorted_list_sum(["a", "a", "bb", "bb", "c"]) == ["bb", "bb"]


def test_r1_nao_depende_da_ordem_de_entrada():
    assert sorted_list_sum(["bbbb", "aa", "cccc"]) == ["aa", "bbbb", "cccc"]
    assert sorted_list_sum(["cccc", "bbbb", "aa"]) == ["aa", "bbbb", "cccc"]


def test_r1_comparacao_alfabetica_maiusculas_antes_de_minusculas():
    # Ordenação lexicográfica padrão do Python: 'A' (65) < 'a' (97).
    assert sorted_list_sum(["ab", "AB"]) == ["AB", "ab"]


def test_r1_strings_com_caracteres_nao_ascii_tem_len_por_codepoint():
    # "é" é um único code point: len == 1 (ímpar) -> removida.
    # "ñu" tem len == 2 (par) -> mantida.
    assert sorted_list_sum(["é", "ñu"]) == ["ñu"]


def test_r1_strings_com_espacos_contam_no_comprimento():
    # "a b" tem len 3 (ímpar) -> removida; "ab " tem len 3 -> removida;
    # "a  " tem len 3 -> removida; "a b!" tem len 4 -> mantida.
    assert sorted_list_sum(["a b", "ab ", "a  ", "a b!"]) == ["a b!"]


def test_r1_nao_modifica_lista_de_entrada_de_forma_observavel_no_retorno():
    # Comportamento atual: a entrada é reordenada in-place (lst.sort()).
    entrada = ["bb", "aa", "c"]
    resultado = sorted_list_sum(entrada)
    assert resultado == ["aa", "bb"]
    assert entrada == ["aa", "bb", "c"]


def test_r1_retorna_nova_lista_nao_alias_da_entrada():
    entrada = ["aa", "bb"]
    resultado = sorted_list_sum(entrada)
    assert resultado is not entrada


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(sorted_list_sum(["aa"]), list)


# ---------------------------------------------------------------------------
# R1 — Valores-limite de paridade (len % 2 == 0 vs != 0)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("tamanho", [0, 2, 4, 10, 100])
def test_r1_limite_comprimento_par_e_mantido(tamanho):
    s = "x" * tamanho
    assert sorted_list_sum([s]) == [s]


@pytest.mark.parametrize("tamanho", [1, 3, 5, 11, 101])
def test_r1_limite_comprimento_impar_e_removido(tamanho):
    s = "x" * tamanho
    assert sorted_list_sum([s]) == []


def test_r1_limite_par_e_impar_adjacentes_juntos():
    # 1 (ímpar) removido, 2 (par) mantido, 3 (ímpar) removido, 4 (par) mantido.
    entrada = ["a", "bb", "ccc", "dddd"]
    assert sorted_list_sum(entrada) == ["bb", "dddd"]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: não tratadas explicitamente)
# ---------------------------------------------------------------------------



def test_r1_lista_com_inteiro_levanta_typeerror():
    # A regra diz que a lista é sempre de strings; o código atual falha
    # ao chamar len() em int.
    with pytest.raises(TypeError):
        sorted_list_sum(["aa", 3])


def test_r1_lista_com_inteiro_no_primeiro_elemento_levanta_typeerror():
    # sort() com mistura de tipos falha antes do len().
    with pytest.raises(TypeError):
        sorted_list_sum([3, "aa"])






def test_r1_tupla_e_aceita_mas_falha_no_sort():
    # tuplas não têm .sort(); comportamento atual levanta AttributeError.
    with pytest.raises(AttributeError):
        sorted_list_sum(("aa", "bb"))
