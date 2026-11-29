import pytest

from alvo import unique


# R1 — Retorna os elementos únicos de uma lista, em ordem crescente.

def test_r1_exemplo_da_docstring():
    # R1: exemplo explícito da especificação
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_remove_duplicatas_e_ordena():
    # R1: remove repetições e ordena o resultado
    assert unique([4, 1, 4, 2, 1]) == [1, 2, 4]


def test_r1_lista_ja_unica_e_ordenada_permanece_igual():
    # R1: sem duplicatas, o resultado são os mesmos elementos em ordem crescente
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_lista_desordenada_sem_duplicatas_e_ordenada():
    # R1: ordenação crescente mesmo sem duplicatas
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    # R1 (valor-limite): lista vazia não possui elementos a retornar
    assert unique([]) == []


def test_r1_lista_com_um_elemento():
    # R1 (valor-limite): único elemento é retornado como está
    assert unique([7]) == [7]


def test_r1_todos_elementos_iguais_retorna_um_elemento():
    # R1 (valor-limite): todas as ocorrências colapsam em uma só
    assert unique([2, 2, 2, 2]) == [2]


def test_r1_numeros_negativos_e_zero():
    # R1: a ordenação considera valores negativos e zero
    assert unique([0, -1, 3, -1, 0, -5]) == [-5, -1, 0, 3]


def test_r1_resultado_e_uma_lista():
    # R1: o tipo de retorno é uma lista
    assert isinstance(unique([3, 1, 3]), list)


def test_r1_nao_modifica_a_lista_original():
    # R1: o resultado é uma nova lista; a entrada não é alterada
    entrada = [5, 3, 5, 2]
    unique(entrada)
    assert entrada == [5, 3, 5, 2]


def test_r1_elementos_de_tipo_str_sao_ordenados_lexicograficamente():
    # R1: elementos únicos ordenados (ordem natural dos tipos)
    assert unique(["b", "a", "b", "c"]) == ["a", "b", "c"]
