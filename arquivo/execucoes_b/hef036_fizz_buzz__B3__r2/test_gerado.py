"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro menor que 50 divisível por 11 ou 13 contém o dígito 7
    r = fizz_buzz(50)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 77 (divisível por 11) e 70 (divisível por 13? não, 70 não é múltiplo de 13; 70 é múltiplo de 7 mas não de 11/13) — conta a ocorrência do dígito 7 em múltiplos de 11 ou 13 abaixo
    r = fizz_buzz(78)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: inclui 77 e 78 (não 79), verificando contagem acumulada de 7s
    r = fizz_buzz(79)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/fronteira] n = 0: nenhum inteiro menor que 0 é considerado, resultado zero
    r = fizz_buzz(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] n = 1: apenas o 0 está no intervalo considerado; 0 é divisível por 11, mas não contém o dígito 7
    r = fizz_buzz(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] n = 7 (limite inferior do dígito 7): 0 a 6 não contêm 7
    r = fizz_buzz(7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] n = 8: inclui o 7 isolado, mas 7 não é divisível por 11 nem 13, logo não conta
    r = fizz_buzz(8)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] n = 11: o 0 é divisível por 11 e não contém 7; resultado zero
    r = fizz_buzz(11)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] n = 12: o 11 é divisível por 11 mas não contém 7; resultado zero
    r = fizz_buzz(12)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] n = 13: o 13 não tem o dígito 7; 0 e 11 também não; resultado zero
    r = fizz_buzz(13)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] n = 14: inclui 13 (divisível por 13, sem dígito 7) e 11 e 0; resultado zero
    r = fizz_buzz(14)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/normal] n = 17: nenhum múltiplo de 11 ou 13 abaixo de 17 contém 7 (13 é o único candidato com dígito 1)
    r = fizz_buzz(17)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] n = 18 cruza o 17 que não é múltiplo; verifica que 17 não é contado pois não é divisível por 11 ou 13
    r = fizz_buzz(18)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] n = 30: múltiplos de 11/13 abaixo de 30 (0,11,13,22,26) sem dígito 7; resultado zero
    r = fizz_buzz(30)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] n = 71: inclui 70? (não é múltiplo de 11/13) e 65 (múltiplo de 13, sem 7) e 66, 52; verifica que 7 isolado em dezena não é contado indevidamente
    r = fizz_buzz(71)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/normal] n = 100: múltiplos de 11 ou 13 abaixo de 100 contendo dígito 7, como 77 e 91; verifica contagem
    r = fizz_buzz(100)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c17_r1():
    # [R1/normal] n = 27: múltiplos de 13 com dígito 7 (sem 27 incluído, pois 27 não é menor que 27) — verifica limite estrito 'menor que n'
    r = fizz_buzz(27)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/fronteira] n = 77: 77 é excluído (estritamente menor que n), e apenas números anteriores são considerados
    r = fizz_buzz(77)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] Entrada negativa: fora do domínio descrito, regras não definem comportamento; caso omitido por não ter especificação
    r = fizz_buzz(-5)
    assert type(r).__name__ == 'int'
    assert r == 0
