"""Testes gerados pela condição B2 (agente v2) para hef135_can_arrange."""

import math

import pytest

from alvo import can_arrange


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: o maior índice cujo elemento não é maior que o anterior é 3 (4 > 3)
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: sequência crescente sem nenhum elemento menor que o anterior retorna -1
    assert can_arrange([1, 2, 3]) == -1


def test_c3_r1():
    # [R1/normal] Uma única violação no meio da lista, índice 1 (2 < 5)
    assert can_arrange([5, 2, 6]) == 1


def test_c4_r1():
    # [R1/normal] Lista estritamente decrescente: todos os índices de 1 em diante violam; deve retornar o maior, que é o último índice
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_c5_r1():
    # [R1/normal] Duas violações; deve retornar o maior índice (índice 4 com 1 < 7)
    assert can_arrange([1, 3, 2, 7, 1, 9]) == 4


def test_c6_r1():
    # [R1/normal] Violação apenas no início: índice 1 (1 < 10), restante crescente
    assert can_arrange([10, 1, 11, 12]) == 1


def test_c7_r1():
    # [R1/normal] Violação apenas no final: último índice (2 < 9)
    assert can_arrange([1, 5, 9, 2]) == 3


def test_c8_r1():
    # [R1/normal] Valores negativos com violação no índice 2 (-5 < -1)
    assert can_arrange([-3, -1, -5, 0]) == 2


def test_c9_r1():
    # [R1/normal] Valores negativos totalmente crescentes retornam -1
    assert can_arrange([-10, -5, -2, 0]) == -1


def test_c10_r1():
    # [R1/normal] Números decimais com violação no índice 2 (0.5 < 0.9)
    assert can_arrange([0.1, 0.9, 0.5, 1.2]) == 2


def test_c11_r1():
    # [R1/normal] Maior índice com violação entre várias quedas: índice 3 (2 < 4), mesmo havendo violação anterior em 1
    assert can_arrange([3, 1, 4, 2, 6]) == 3


def test_c12_r1():
    # [R1/normal] Lista de números grandes com violação no índice 3
    assert can_arrange([1000, 2000, 3000, 2500, 4000]) == 3


def test_c13_r1():
    # [R1/normal] Permutação com queda no final, índice 4 (1 < 5)
    assert can_arrange([2, 3, 4, 5, 1]) == 4


def test_c14_r1():
    # [R1/normal] Lista de dois elementos crescente retorna -1
    assert can_arrange([1, 2]) == -1


def test_c15_r1():
    # [R1/normal] Lista de dois elementos decrescente retorna índice 1
    assert can_arrange([2, 1]) == 1


def test_c16_r1():
    # [R1/fronteira] Lista de um único elemento: não há elemento anterior, retorna -1
    assert can_arrange([7]) == -1


def test_c17_r1():
    # [R1/fronteira] Lista vazia: nenhum elemento viola a condição, retorna -1
    assert can_arrange([]) == -1


def test_c18_r1():
    # [R1/fronteira] Limite inferior do índice: índice 1 é o primeiro elemento comparável (2 < 1 não; 1 < 2 não) — lista com violação só no índice 1 retorna 1
    assert can_arrange([2, 1, 3]) == 1


def test_c19_r1():
    # [R1/fronteira] Índice 0 nunca é reportado, mesmo que seja o maior valor da lista
    assert can_arrange([100, 1, 2]) == 1


def test_c20_r1():
    # [R1/fronteira] Diferença mínima entre vizinhos (0.001 < 0.002) é considerada violação no índice 1
    assert can_arrange([0.002, 0.001, 0.003]) == 1


def test_c21_r1():
    # [R1/fronteira] Lista com inteiros muito grandes, violação no índice 2
    assert can_arrange([10**30, 10**31, 10**30 + 1]) == 2


def test_c22_r1():
    # [R1/invalida] Entrada None não é uma lista; a função deve falhar ao tentar acessar elementos
    with pytest.raises(TypeError):
        can_arrange(None)


def test_c23_r1():
    # [R1/invalida] Entrada inteiro não é sequência indexável
    with pytest.raises(TypeError):
        can_arrange(5)
