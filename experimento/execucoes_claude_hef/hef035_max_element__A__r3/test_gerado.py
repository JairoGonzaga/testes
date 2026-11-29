import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista (exemplos da docstring)

def test_r1_exemplo_docstring_lista_simples():
    # R1: exemplo da docstring com lista de inteiros positivos
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_lista_com_negativos():
    # R1: exemplo da docstring com valores negativos, repetidos e zero
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_maximo_no_inicio_da_lista():
    # R1: o maior elemento está na primeira posição
    assert max_element([10, 2, 3, 4]) == 10


def test_r1_maximo_no_fim_da_lista():
    # R1: o maior elemento está na última posição
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio_da_lista():
    # R1: o maior elemento está no meio da lista
    assert max_element([1, 10, 3]) == 10


def test_r1_elemento_unico():
    # R1 (valor-limite): lista com um único elemento retorna esse elemento
    assert max_element([7]) == 7


def test_r1_elemento_unico_negativo():
    # R1 (valor-limite): lista com um único elemento negativo
    assert max_element([-4]) == -4


def test_r1_todos_negativos():
    # R1: o maior é o menos negativo
    assert max_element([-10, -3, -7, -20]) == -3


def test_r1_elementos_repetidos_no_maximo():
    # R1: o máximo aparece repetido; o valor retornado é o próprio máximo
    assert max_element([4, 9, 9, 2]) == 9


def test_r1_todos_iguais():
    # R1 (valor-limite): todos os elementos iguais
    assert max_element([5, 5, 5, 5]) == 5


def test_r1_zero_como_maximo():
    # R1: zero é o maior elemento quando todos os demais são negativos
    assert max_element([-1, -2, 0, -3]) == 0


def test_r1_floats():
    # R1: funciona com números de ponto flutuante
    assert max_element([1.5, 2.25, -0.5]) == 2.25


def test_r1_maximo_como_ultimo_com_negativos():
    # R1: maior elemento após valores negativos
    assert max_element([-5, -1]) == -1
