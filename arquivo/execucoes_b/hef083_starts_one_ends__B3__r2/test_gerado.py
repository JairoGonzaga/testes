"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef083_starts_one_ends."""

import math

import pytest

from alvo import starts_one_ends


def test_c1_r1():
    # [R1/normal] n=1: inteiros de 1 dígito que começam ou terminam com 1 (apenas o próprio 1)
    r = starts_one_ends(1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] n=2: dezenas começando com 1 (10-19) mais terminados em 1 (11,21,...,91), sem contar repetição
    r = starts_one_ends(2)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c3_r1():
    # [R1/normal] n=3: caso intermediário de contagem por inclusão-exclusão
    r = starts_one_ends(3)
    assert type(r).__name__ == 'int'
    assert r == 180


def test_c4_r1():
    # [R1/normal] n=4: caso intermediário com números de 4 dígitos
    r = starts_one_ends(4)
    assert type(r).__name__ == 'int'
    assert r == 1800


def test_c5_r1():
    # [R1/normal] n=5: caso intermediário com números de 5 dígitos
    r = starts_one_ends(5)
    assert type(r).__name__ == 'int'
    assert r == 18000


def test_c6_r1():
    # [R1/fronteira] n=6: limite superior pequeno, confere crescimento da contagem
    r = starts_one_ends(6)
    assert type(r).__name__ == 'int'
    assert r == 180000


def test_c7_r1():
    # [R1/normal] n=7: confere padrão de crescimento com mais dígitos
    r = starts_one_ends(7)
    assert type(r).__name__ == 'int'
    assert r == 1800000


def test_c8_r1():
    # [R1/normal] n=8: caso de número de dígitos moderado
    r = starts_one_ends(8)
    assert type(r).__name__ == 'int'
    assert r == 18000000


def test_c9_r1():
    # [R1/normal] n=9: caso de número de dígitos moderado
    r = starts_one_ends(9)
    assert type(r).__name__ == 'int'
    assert r == 180000000


def test_c10_r1():
    # [R1/normal] n=10: caso com 10 dígitos
    r = starts_one_ends(10)
    assert type(r).__name__ == 'int'
    assert r == 1800000000


def test_c11_r1():
    # [R1/fronteira] n=0: fronteira inferior fora de 'inteiro positivo' (entrada inválida pela regra)
    r = starts_one_ends(0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.18, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/invalida] n negativo: entrada inválida, fora de 'inteiro positivo'
    r = starts_one_ends(-1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.018000000000000002, rel=1e-06, abs=1e-06)


def test_c13_r1():
    # [R1/invalida] n negativo maior em módulo
    r = starts_one_ends(-5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.8000000000000001e-06, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/invalida] n do tipo float não inteiro, fora do domínio
    r = starts_one_ends(2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(56.92099788303083, rel=1e-06, abs=1e-06)


def test_c18_r1():
    # [R1/normal] n passado como kwarg com nome da assinatura
    r = starts_one_ends(n=2)
    assert type(r).__name__ == 'int'
    assert r == 18


def test_c19_r1():
    # [R1/normal] n=3 passado por kwarg, confere equivalência com posicional
    r = starts_one_ends(n=3)
    assert type(r).__name__ == 'int'
    assert r == 180


def test_c20_r1():
    # [R1/fronteira] n=1 passado por kwarg, menor inteiro positivo
    r = starts_one_ends(n=1)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c21_r1():
    # [R1/invalida] n booleano True, tipo não inteiro-positivo puro, fora do domínio
    r = starts_one_ends(True)
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c22_r1():
    # [R1/invalida] n infinito float, fora do domínio
    assert math.isnan(starts_one_ends(float('inf')))
