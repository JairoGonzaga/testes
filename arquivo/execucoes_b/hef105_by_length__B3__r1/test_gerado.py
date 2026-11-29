"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista mista de dígitos 1-9 com repetições, deve ordenar, inverter e converter para nomes
    r = by_length([2, 1, 1, 4, 5, 8, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/normal] Lista com um único dígito válido
    r = by_length([5])
    assert type(r).__name__ == 'list'
    assert r == ['Five']


def test_c3_r1():
    # [R1/normal] Lista já ordenada de forma crescente, verificando a inversão
    r = by_length([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Two', 'One']


def test_c4_r1():
    # [R1/normal] Lista já ordenada de forma decrescente
    r = by_length([9, 8, 7])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight', 'Seven']


def test_c5_r1():
    # [R1/normal] Todos os nove dígitos embaralhados, cobrindo o mapeamento completo
    r = by_length([9, 3, 1, 7, 5, 2, 8, 4, 6])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c6_r1():
    # [R1/normal] Elementos repetidos, verificando que todas as ocorrências são mantidas
    r = by_length([3, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Three', 'Three']


def test_c7_r1():
    # [R1/normal] Apenas dígitos válidos fora de ordem e com repetição de extremos
    r = by_length([9, 1, 9, 1])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Nine', 'One', 'One']


def test_c8_r1():
    # [R1/fronteira] Limite inferior válido: valor 1 isolado é convertido para 'One'
    r = by_length([1])
    assert type(r).__name__ == 'list'
    assert r == ['One']


def test_c9_r1():
    # [R1/fronteira] Limite superior válido: valor 9 isolado é convertido para 'Nine'
    r = by_length([9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine']


def test_c10_r1():
    # [R1/fronteira] Valor 0 logo abaixo do limite inferior deve ser ignorado
    r = by_length([0, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Two']


def test_c11_r1():
    # [R1/fronteira] Valor 10 logo acima do limite superior deve ser ignorado
    r = by_length([10, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Two']


def test_c12_r1():
    # [R1/fronteira] Limites 1 e 9 juntos com valor interno, verificando ambos os extremos
    r = by_length([1, 5, 9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Five', 'One']


def test_c13_r1():
    # [R1/invalida] Lista vazia deve retornar lista vazia
    r = by_length([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/invalida] Número negativo fora do intervalo deve ser ignorado
    r = by_length([1, -1, 55])
    assert type(r).__name__ == 'list'
    assert r == ['One']


def test_c15_r1():
    # [R1/invalida] Somente valores fora do intervalo resultam em lista vazia
    r = by_length([0, 10, -3, 100])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c16_r1():
    # [R1/invalida] Valores fora do intervalo misturados com dígitos válidos, que devem ser filtrados
    r = by_length([12, 4, -5, 7, 0])
    assert type(r).__name__ == 'list'
    assert r == ['Seven', 'Four']


def test_c17_r1():
    # [R1/normal] Valores fora do intervalo intercalados com válidos mantêm apenas os válidos na ordem invertida
    r = by_length([3, 20, 1, 15, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Two', 'One']


def test_c18_r1():
    # [R1/normal] Lista contendo apenas o valor 1 repetido
    r = by_length([1, 1, 1, 1])
    assert type(r).__name__ == 'list'
    assert r == ['One', 'One', 'One', 'One']


def test_c19_r1():
    # [R1/normal] Lista com um valor válido seguido de vários inválidos grandes
    r = by_length([4, 100, 200, 300])
    assert type(r).__name__ == 'list'
    assert r == ['Four']


def test_c20_r1():
    # [R1/normal] Dígitos válidos em ordem aleatória com pares repetidos
    r = by_length([6, 2, 6, 2, 4])
    assert type(r).__name__ == 'list'
    assert r == ['Six', 'Six', 'Four', 'Two', 'Two']


def test_c22_r1():
    # [R1/fronteira] Par de limites 8 e 9 com valor 0 descartado, verificando ordenação no topo da faixa
    r = by_length([8, 0, 9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight']
