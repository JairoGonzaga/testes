import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista (exemplos da docstring)

def test_r1_exemplo_docstring_lista_simples():
    # R1: exemplo da docstring com lista de inteiros positivos
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_lista_mista():
    # R1: exemplo da docstring com negativos, zero e repetições
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_maximo_no_inicio():
    # R1: o maior elemento está na primeira posição
    assert max_element([10, 1, 2, 3]) == 10


def test_r1_maximo_no_fim():
    # R1: o maior elemento está na última posição
    assert max_element([1, 2, 3, 10]) == 10


def test_r1_maximo_no_meio():
    # R1: o maior elemento está no meio da lista
    assert max_element([1, 10, 3]) == 10


def test_r1_todos_negativos():
    # R1: o maior elemento deve ser o de menor magnitude entre negativos
    assert max_element([-5, -1, -10, -3]) == -1


def test_r1_mistura_negativos_e_zero():
    # R1: zero deve ser retornado quando é o maior
    assert max_element([-7, -2, 0, -9]) == 0


def test_r1_elemento_unico():
    # R1 (valor-limite): lista com um único elemento retorna esse elemento
    assert max_element([42]) == 42


def test_r1_elemento_unico_negativo():
    # R1 (valor-limite): lista com um único elemento negativo
    assert max_element([-42]) == -42


def test_r1_elementos_repetidos():
    # R1: maior valor repetido deve retornar o valor (não a contagem)
    assert max_element([4, 7, 7, 2, 7]) == 7


def test_r1_todos_iguais():
    # R1 (valor-limite): todos os elementos iguais
    assert max_element([3, 3, 3, 3]) == 3


def test_r1_floats():
    # R1: elementos de ponto flutuante
    assert max_element([1.5, 2.25, -0.5]) == 2.25


def test_r1_nao_modifica_a_lista():
    # R1: a função apenas retorna o máximo; não deve alterar a entrada
    entrada = [5, 3, 9, 1]
    max_element(entrada)
    assert entrada == [5, 3, 9, 1]
