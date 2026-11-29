import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista (exemplos da docstring)

def test_r1_exemplo_docstring_lista_simples():
    # R1: exemplo da docstring com lista de inteiros positivos
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_lista_com_negativos():
    # R1: exemplo da docstring com negativos, zero e repetições
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_maximo_no_inicio_da_lista():
    # R1: o máximo está na primeira posição
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_fim_da_lista():
    # R1: o máximo está na última posição
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio_da_lista():
    # R1: o máximo está no meio da lista
    assert max_element([1, 10, 3]) == 10


def test_r1_elemento_unico():
    # R1 (valor-limite): lista com um único elemento retorna esse elemento
    assert max_element([7]) == 7


def test_r1_elemento_unico_negativo():
    # R1 (valor-limite): lista com um único elemento negativo
    assert max_element([-7]) == -7


def test_r1_todos_negativos():
    # R1: o maior elemento é o menos negativo
    assert max_element([-5, -1, -10, -3]) == -1


def test_r1_todos_iguais():
    # R1: quando todos os elementos são iguais, retorna esse valor
    assert max_element([4, 4, 4, 4]) == 4


def test_r1_com_zero_como_maximo():
    # R1: zero é o maior elemento quando todos os demais são negativos
    assert max_element([-3, -1, 0, -2]) == 0


def test_r1_valores_repetidos_do_maximo():
    # R1: maior valor repetido ainda é retornado corretamente
    assert max_element([3, 9, 9, 2]) == 9


def test_r1_floats():
    # R1: a função opera sobre números reais, não apenas inteiros
    assert max_element([1.5, 2.25, -0.5]) == 2.25


def test_r1_nao_altera_a_lista_original():
    # R1: a busca do máximo não deve modificar a entrada
    entrada = [3, 1, 2]
    max_element(entrada)
    assert entrada == [3, 1, 2]
