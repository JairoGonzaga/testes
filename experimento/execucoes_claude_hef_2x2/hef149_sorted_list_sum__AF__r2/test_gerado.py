import pytest
from alvo import sorted_list_sum


# R1 — Remove strings de comprimento ímpar e retorna as restantes ordenadas
# por comprimento crescente; empates são ordenados alfabeticamente.

def test_r1_exemplo_docstring_um_resultado():
    # Exemplo da docstring: "a" e "aaa" têm comprimento ímpar e são removidos
    assert sorted_list_sum(["aa", "a", "aaa"]) == ["aa"]


def test_r1_exemplo_docstring_dois_resultados():
    # Exemplo da docstring: remove "a" e "aaa"; "ab" e "cd" têm mesmo comprimento
    # e são ordenados alfabeticamente
    assert sorted_list_sum(["ab", "a", "aaa", "cd"]) == ["ab", "cd"]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: sem elementos, nada a remover nem ordenar
    assert sorted_list_sum([]) == []


def test_r1_todas_strings_de_comprimento_impar_retorna_vazia():
    # Fronteira: todas as strings são removidas
    assert sorted_list_sum(["a", "abc", "abcde"]) == []


def test_r1_todas_strings_de_comprimento_par_sao_mantidas():
    # Todas pares: nenhuma removida
    assert sorted_list_sum(["aa", "abcd", "ab"]) == ["aa", "ab", "abcd"]


def test_r1_ordena_por_comprimento_crescente():
    # Ordem por comprimento: 2 antes de 4 antes de 6 (todas pares)
    assert sorted_list_sum(["abcdef", "ab", "abcd"]) == ["ab", "abcd", "abcdef"]


def test_r1_mesmo_comprimento_ordena_alfabeticamente():
    # Empate de comprimento (2): ordem alfabética
    assert sorted_list_sum(["zz", "aa", "mm"]) == ["aa", "mm", "zz"]


def test_r1_string_vazia_tem_comprimento_par_e_e_mantida():
    # Fronteira: comprimento 0 é par, portanto permanece na lista
    assert sorted_list_sum(["", "a", "ab"]) == ["", "ab"]


def test_r1_preserva_duplicatas():
    # A lista pode conter duplicatas; devem ser mantidas
    assert sorted_list_sum(["aa", "aa", "b"]) == ["aa", "aa"]


def test_r1_duplicatas_ordenadas_junto_com_demais():
    # Duplicatas de mesmo comprimento ficam adjacentes após ordenação alfabética
    assert sorted_list_sum(["cc", "aa", "cc", "aa"]) == ["aa", "aa", "cc", "cc"]


def test_r1_nao_modifica_lista_de_entrada_nao_obrigatorio_mas_resultado_correto():
    # Garante que o resultado é uma lista de strings
    resultado = sorted_list_sum(["bb", "a"])
    assert isinstance(resultado, list)
    assert all(isinstance(s, str) for s in resultado)
    assert resultado == ["bb"]
