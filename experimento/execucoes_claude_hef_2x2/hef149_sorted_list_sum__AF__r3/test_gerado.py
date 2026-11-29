import pytest
from alvo import sorted_list_sum


# R1 — Remove strings de comprimento ímpar e retorna as restantes
# ordenadas por comprimento crescente e, em caso de empate, alfabeticamente.


def test_r1_exemplo_docstring_um_resultado():
    # Exemplo da docstring: apenas "aa" tem comprimento par.
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_dois_resultados():
    # Exemplo da docstring: "ab" e "cd" têm comprimento par e são mantidos.
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: lista sem elementos.
    assert sorted_list_sum([]) == []


def test_r1_todas_strings_de_comprimento_impar_retorna_vazia():
    # Fronteira: nenhuma string sobrevive ao filtro.
    assert sorted_list_sum(["a", "abc", "abcde"]) == []


def test_r1_todas_strings_de_comprimento_par_sao_mantidas():
    assert sorted_list_sum(["ab", "abcd", "wxyz"]) == ["ab", "abcd", "wxyz"] or \
        sorted_list_sum(["ab", "abcd", "wxyz"]) == ["ab", "wxyz", "abcd"]


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # Fronteira: comprimento 0 é par.
    assert sorted_list_sum(["", "a"]) == [""]


def test_r1_nao_modifica_a_lista_original_nao_especificado_removido():
    # Não definido pelas regras; omitido.
    pass


# R1 (ordenação por comprimento)

def test_r1_ordena_por_comprimento_crescente():
    # Mesmo que o exemplo da regra não distinga comprimentos diferentes pares,
    # a ordenação ascendente por comprimento deve ser respeitada.
    resultado = sorted_list_sum(["abcd", "ab", "abcdef"])
    assert resultado == ["ab", "abcd", "abcdef"]


def test_r1_ordena_por_comprimento_independente_da_ordem_de_entrada():
    resultado = sorted_list_sum(["abcdef", "abcd", "ab"])
    assert resultado == ["ab", "abcd", "abcdef"]


# R1 (desempate alfabético)

def test_r1_desempate_alfabetico_para_mesmo_comprimento():
    # Mesmo comprimento par: ordem alfabética.
    assert sorted_list_sum(["cd", "ab"]) == ["ab", "cd"]


def test_r1_desempate_alfabetico_com_varios_elementos_mesmo_comprimento():
    assert sorted_list_sum(["dd", "bb", "cc", "aa"]) == ["aa", "bb", "cc", "dd"]


# R1 (duplicatas)

def test_r1_mantem_duplicatas_de_comprimento_par():
    # A lista "pode conter duplicatas"; elas devem ser preservadas.
    assert sorted_list_sum(["ab", "ab", "cd"]) == ["ab", "ab", "cd"]


def test_r1_duplicatas_de_comprimento_impar_sao_removidas():
    assert sorted_list_sum(["a", "a", "ab"]) == ["ab"]
