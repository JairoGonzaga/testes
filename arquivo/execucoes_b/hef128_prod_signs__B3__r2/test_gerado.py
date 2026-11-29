"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma das magnitudes multiplicada pelo produto dos sinais, com um negativo resulta em valor negativo
    r = prod_signs([1, 2, 2, -4])
    assert type(r).__name__ == 'int'
    assert r == -9


def test_c2_r1():
    # [R1/normal] Array com zero: produto dos sinais é 0, resultado deve ser 0
    r = prod_signs([0, 1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c3_r1():
    # [R1/invalida] Array vazio: a regra exige retornar None
    r = prod_signs([])
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c4_r1():
    # [R1/normal] Único elemento positivo: sinal +1, resultado é a própria magnitude
    r = prod_signs([5])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c5_r1():
    # [R1/normal] Único elemento negativo: sinal -1, resultado é o oposto da magnitude
    r = prod_signs([-5])
    assert type(r).__name__ == 'int'
    assert r == -5


def test_c6_r1():
    # [R1/normal] Único elemento zero: resultado 0
    r = prod_signs([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/normal] Dois negativos: produto dos sinais é positivo, resultado positivo
    r = prod_signs([-2, -3])
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c8_r1():
    # [R1/normal] Três negativos: produto dos sinais é negativo
    r = prod_signs([-1, -2, -3])
    assert type(r).__name__ == 'int'
    assert r == -6


def test_c9_r1():
    # [R1/normal] Todos positivos com magnitudes diferentes
    r = prod_signs([1, 2, 3])
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c10_r1():
    # [R1/normal] Mistura de positivos e negativos sem zero, número par de negativos
    r = prod_signs([3, -1, 2, -4])
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c11_r1():
    # [R1/normal] Zero no meio de negativos: produto dos sinais é zero, resultado 0
    r = prod_signs([-2, 0, -3])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] Vários zeros e positivos: resultado 0
    r = prod_signs([0, 0, 4])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/fronteira] Fronteira de sinal: valor 1 e valor -1 em conjunto
    r = prod_signs([1, -1])
    assert type(r).__name__ == 'int'
    assert r == -2


def test_c14_r1():
    # [R1/fronteira] Fronteira de magnitude: elementos repetidos em módulo com sinais opostos
    r = prod_signs([2, -2])
    assert type(r).__name__ == 'int'
    assert r == -4


def test_c15_r1():
    # [R1/fronteira] Par de negativos com magnitude 1 nos dois lados
    r = prod_signs([-1, -1])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c16_r1():
    # [R1/fronteira] Zero como único elemento de um array com negativos e positivos
    r = prod_signs([0, -7, 7])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Quatro negativos: número par de sinais negativos, resultado positivo
    r = prod_signs([-1, -1, -1, -1])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c18_r1():
    # [R1/normal] Magnitudes maiores com um negativo, verificando soma de magnitudes
    r = prod_signs([10, -20, 30])
    assert type(r).__name__ == 'int'
    assert r == -60


def test_c19_r1():
    # [R1/normal] Array com um único elemento negativo de magnitude 1
    r = prod_signs([-1])
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/normal] Array com apenas positivos e um zero no final
    r = prod_signs([4, 5, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/fronteira] Fronteira de tamanho: array com dois elementos, ambos zero
    r = prod_signs([0, 0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado: negativo no início
    r = prod_signs([-4, 2, 2, 1])
    assert type(r).__name__ == 'int'
    assert r == -9
