"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef090_next_smallest."""

import math

import pytest

from alvo import next_smallest


def test_c1_r1():
    # [R1/normal] Lista ordenada crescente; deve retornar o segundo menor (2)
    r = next_smallest([1, 2, 3, 4, 5])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c2_r1():
    # [R1/normal] Lista desordenada; o segundo menor deve ser encontrado independentemente da ordem (2)
    r = next_smallest([5, 1, 4, 3, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Lista com dois elementos distintos; retorna o maior, que é o segundo menor
    r = next_smallest([7, 3])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c4_r1():
    # [R1/normal] Lista com três elementos fora de ordem
    r = next_smallest([9, 4, 6])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c5_r1():
    # [R1/normal] Menor elemento no meio da lista
    r = next_smallest([3, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c6_r1():
    # [R1/normal] Lista com números negativos
    r = next_smallest([-5, -1, -3])
    assert type(r).__name__ == 'int'
    assert r == -3


def test_c7_r1():
    # [R1/normal] Lista mista com negativos e positivos
    r = next_smallest([0, -2, 5, 3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Lista em ordem decrescente
    r = next_smallest([4, 3, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c9_r1():
    # [R1/normal] Duplicatas do menor valor seguidas de um valor maior: o segundo menor distinto é o maior valor
    r = next_smallest([1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c10_r1():
    # [R1/normal] Duplicatas no meio: segundo menor distinto é 2
    r = next_smallest([2, 1, 1, 3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c11_r1():
    # [R1/normal] Zero como menor elemento
    r = next_smallest([0, 5, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c12_r1():
    # [R1/normal] Valores grandes porém pequenos o suficiente para cálculo rápido
    r = next_smallest([100, 50, 75])
    assert type(r).__name__ == 'int'
    assert r == 75


def test_c13_r1():
    # [R1/fronteira] Lista vazia: não existe segundo elemento, deve retornar None
    r = next_smallest([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c14_r1():
    # [R1/fronteira] Um único elemento: não existe segundo menor, deve retornar None
    r = next_smallest([5])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c15_r1():
    # [R1/fronteira] Dois elementos iguais: não há segundo menor distinto, deve retornar None
    r = next_smallest([1, 1])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/fronteira] Vários elementos todos iguais: deve retornar None
    r = next_smallest([2, 2, 2, 2])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c17_r1():
    # [R1/fronteira] Limite inferior do caso válido: exatamente dois elementos distintos já produz resultado
    r = next_smallest([2, 1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c18_r1():
    # [R1/fronteira] Logo acima do limite: três elementos com exatamente dois distintos menores iguais
    r = next_smallest([1, 1, 1, 2])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c19_r1():
    # [R1/fronteira] Lista com único valor repetido e um outro distinto, testando a fronteira de distinção
    r = next_smallest([3, 3, 3, 7])
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c20_r1():
    # [R1/normal] Lista longa com valores pequenos e menor elemento no final
    r = next_smallest([8, 6, 9, 7, 5, 4, 3, 1])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c21_r1():
    # [R1/normal] Segundo menor repetido: 1 é menor, 2 aparece várias vezes e é o segundo menor distinto
    r = next_smallest([1, 2, 2, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c22_r1():
    # [R1/normal] Lista com negativos repetidos, verificando comparação com distinção
    r = next_smallest([-1, -1, -2, 0])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c23_r1():
    # [R1/invalida] Entrada não é lista de inteiros (string); o comportamento não é definido pelas regras, mas a especificação exige lista de inteiros
    r = next_smallest('abc')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c24_r1():
    # [R1/normal] Lista com exatamente três elementos distintos fora de ordem
    r = next_smallest([10, 30, 20])
    assert type(r).__name__ == 'int'
    assert r == 20
