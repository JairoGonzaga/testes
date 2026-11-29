"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena, inverte e converte dígitos 1-9 em nomes por extenso
    r = by_length([2, 1, 1, 4, 5, 8, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/fronteira] Array vazio retorna lista vazia
    r = by_length([])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Número estranho (negativo e maior que 9) é ignorado
    r = by_length([1, -1, 55])
    assert type(r).__name__ == 'list'
    assert r == ['One']


def test_c4_r1():
    # [R1/fronteira] Limite inferior: valor 1 é incluído e convertido em 'One'
    r = by_length([1])
    assert type(r).__name__ == 'list'
    assert r == ['One']


def test_c5_r1():
    # [R1/fronteira] Logo abaixo do limite inferior: valor 0 é ignorado
    r = by_length([0])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c6_r1():
    # [R1/fronteira] Limite superior: valor 9 é incluído e convertido em 'Nine'
    r = by_length([9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine']


def test_c7_r1():
    # [R1/fronteira] Logo acima do limite superior: valor 10 é ignorado
    r = by_length([10])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c8_r1():
    # [R1/fronteira] Par de limites 1 e 9 juntos: ordenação e inversão corretas
    r = by_length([9, 1])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'One']


def test_c9_r1():
    # [R1/normal] Todos os dígitos de 1 a 9 em ordem embaralhada
    r = by_length([5, 3, 9, 1, 7, 2, 8, 4, 6])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c10_r1():
    # [R1/normal] Lista somente com elementos fora do intervalo resulta em lista vazia
    r = by_length([0, -5, 10, 100])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/normal] Elemento único dentro do intervalo
    r = by_length([4])
    assert type(r).__name__ == 'list'
    assert r == ['Four']


def test_c12_r1():
    # [R1/normal] Valores repetidos são todos preservados e convertidos
    r = by_length([3, 3, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Three', 'Three']


def test_c13_r1():
    # [R1/normal] Mistura de válidos e inválidos: apenas os válidos aparecem no resultado
    r = by_length([2, 0, 7, 12, -3, 5])
    assert type(r).__name__ == 'list'
    assert r == ['Seven', 'Five', 'Two']


def test_c14_r1():
    # [R1/normal] Lista já ordenada decrescente: resultado deve ser ordenado crescente e depois invertido
    r = by_length([9, 8, 7, 6])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight', 'Seven', 'Six']


def test_c15_r1():
    # [R1/normal] Lista já ordenada crescente
    r = by_length([1, 2, 3])
    assert type(r).__name__ == 'list'
    assert r == ['Three', 'Two', 'One']


def test_c16_r1():
    # [R1/normal] Um único dígito repetido várias vezes com valores estranhos intercalados
    r = by_length([1, 100, 1, -1, 1])
    assert type(r).__name__ == 'list'
    assert r == ['One', 'One', 'One']


def test_c17_r1():
    # [R1/normal] Lista com dois elementos válidos iguais e um inválido grande
    r = by_length([6, 6, 50])
    assert type(r).__name__ == 'list'
    assert r == ['Six', 'Six']


def test_c18_r1():
    # [R1/fronteira] Valores 8 e 2 para verificar mapeamento correto de nomes intermediários
    r = by_length([8, 2])
    assert type(r).__name__ == 'list'
    assert r == ['Eight', 'Two']


def test_c19_r1():
    # [R1/normal] Lista grande de dígitos válidos com repetições
    r = by_length([4, 4, 1, 9, 9, 2, 2, 2, 5])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Nine', 'Five', 'Four', 'Four', 'Two', 'Two', 'Two', 'One']


def test_c20_r1():
    # [R1/invalida] Entrada somente com números negativos resulta em lista vazia
    r = by_length([-1, -2, -9])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/normal] Par de valores fora do intervalo ao redor de dígitos válidos (0 e 10) não altera o resultado
    r = by_length([0, 3, 10])
    assert type(r).__name__ == 'list'
    assert r == ['Three']


def test_c22_r1():
    # [R1/normal] Sequência 1 a 9 completa em ordem crescente
    r = by_length([1, 2, 3, 4, 5, 6, 7, 8, 9])
    assert type(r).__name__ == 'list'
    assert r == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']
