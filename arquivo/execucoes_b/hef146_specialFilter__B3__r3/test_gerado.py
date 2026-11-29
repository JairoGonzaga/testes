"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef146_specialFilter."""

import math

import pytest

from alvo import specialFilter


def test_c1_r1():
    # [R1/normal] Exemplo 1 da docstring: 15 (>10, primeiro 1 e último 5 ímpares), -73 (>10 em módulo, 7 e 3 ímpares), 14 (último dígito par), -15 (negativo, não >10)
    r = specialFilter([15, -73, 14, -15])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c2_r1():
    # [R1/normal] Exemplo 2 da docstring: 33 e 45 e 21 e 109 qualificam conforme regras; -2 e -3 não
    r = specialFilter([33, -2, -3, 45, 21, 109])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Lista vazia deve retornar 0
    r = specialFilter([])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Nenhum elemento maior que 10
    r = specialFilter([1, 3, 5, 7, 9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/normal] Único elemento válido: 11 (>10, primeiro e último dígito 1)
    r = specialFilter([11])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/fronteira] Valor 10 não é maior que 10, mesmo com dígitos ímpares ausentes; deve ser excluído
    r = specialFilter([10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] Valor 9 (ímpar, único dígito) não é >10 e deve ser excluído
    r = specialFilter([9])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Número com primeiro dígito par (2) e último ímpar (5): não qualifica
    r = specialFilter([25])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/normal] Número com primeiro dígito ímpar (3) e último par (4): não qualifica
    r = specialFilter([34])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Número com primeiro e último dígitos ímpares (3 e 9): qualifica
    r = specialFilter([39])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Dígito ímpar 1 como primeiro e último (101): qualifica por ser >10
    r = specialFilter([101])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] Dígito 0 (par) como último dígito de 110: não qualifica
    r = specialFilter([110])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] Negativo com dígitos ímpares: -13 é avaliado pelo módulo 13 (>10, 1 e 3 ímpares) e qualifica
    r = specialFilter([-13])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] Negativo com último dígito par: -12 não qualifica
    r = specialFilter([-12])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Negativo de valor igual a 10 (-10): não é maior que 10 em módulo, deve ser excluído
    r = specialFilter([-10])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] Número de um único dígito >10 não existe; lista só com 0 deve retornar 0
    r = specialFilter([0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] Lista com repetições: 11 e 11 contam separadamente
    r = specialFilter([11, 11, 11])
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c19_r1():
    # [R1/normal] Mistura de positivos e negativos qualificando e não qualificando
    r = specialFilter([11, -11, 12, -12, 19, -19])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c20_r1():
    # [R1/normal] Números grandes com primeiro e último dígitos ímpares (1357, 9999)
    r = specialFilter([1357, 9999, 2468])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c21_r1():
    # [R1/invalida] Entrada com elementos não numéricos fora do domínio: a regra não define o comportamento, portanto o caso é apenas de tipo; usar lista de float válido em vez disso
    r = specialFilter([11.0, 13.0])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/fronteira] Valor 1 (ímpar, dígito único, não >10) deve ser excluído
    r = specialFilter([1])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c23_r1():
    # [R1/normal] Números de dois dígitos com ambos ímpares: 13, 15, 17, 19 todos qualificam
    r = specialFilter([13, 15, 17, 19])
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c24_r1():
    # [R1/normal] Números de dois dígitos com primeiro dígito ímpar e último par: 12, 14, 16, 18 não qualificam
    r = specialFilter([12, 14, 16, 18])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c25_r1():
    # [R1/fronteira] Valor 99 (limite superior de dois dígitos, ambos ímpares) qualifica
    r = specialFilter([99])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c26_r1():
    # [R1/normal] Número com dígitos intermediários pares mas extremos ímpares (1 0 3 é 103): qualifica
    r = specialFilter([103])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c27_r1():
    # [R1/normal] Número com extremo ímpar e intermediários ímpares (1 3 5 = 135) qualifica
    r = specialFilter([135])
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c28_r1():
    # [R1/normal] Número negativo grande -1001 (módulo 1001, 1 e 1 ímpares, >10) qualifica
    r = specialFilter([-1001])
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c29_r1():
    # [R1/normal] Lista mista combinando casos qualificados, excluídos e negativos
    r = specialFilter([15, 22, -33, 40, 7, -9, 11])
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c30_r1():
    # [R1/fronteira] Valor 10 com dígito 0 em ambos extremos (100 não tem extremos ímpares) e 19 qualificando na mesma lista
    r = specialFilter([100, 19])
    assert type(r).__name__ == 'int'
    assert r == 1
