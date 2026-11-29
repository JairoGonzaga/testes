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
    # [R1/normal] Exemplo da docstring: 77 (divisível por 11) e 70 (divisível por 13? não; 70 não é múltiplo de 11 ou 13) — conta ocorrências do dígito 7 até 78
    r = fizz_buzz(78)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: inclui o 79, que contribui com mais uma ocorrência
    r = fizz_buzz(79)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/fronteira] n = 0: não há inteiros positivos menores que 0 para considerar
    r = fizz_buzz(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] n = 1: apenas o 0 é menor que 1; 0 é divisível por 11 e contém o dígito 0, não o 7
    r = fizz_buzz(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] n = 8: o único candidato relevante é 7? 7 não é divisível por 11 ou 13, portanto não conta
    r = fizz_buzz(8)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] n = 12: candidatos divisíveis por 11 ou 13 abaixo de 12 incluem 0 e 11, nenhum com dígito 7
    r = fizz_buzz(12)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] n = 14: inclui 13 (divisível por 13), sem dígito 7
    r = fizz_buzz(14)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] n = 7 (sem o 7 incluído): verifica exclusão do próprio limite, nenhum candidato com dígito 7
    r = fizz_buzz(7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Múltiplo de 13 contendo 7: 91 não é < 91; testa 92 (inclui 91, que tem um 9 e um 1, sem 7 — 91 não conta)
    r = fizz_buzz(92)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c12_r1():
    # [R1/normal] Número 70 é múltiplo de 7 e 10, não de 11 ou 13: não deve ser contado. Intervalo até 71
    r = fizz_buzz(71)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] Múltiplo de 11 com dígito 7: 77 é o primeiro com dois 7; intervalo até 100
    r = fizz_buzz(100)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c14_r1():
    # [R1/normal] Múltiplo de 13 com dígito 7: 65 não tem 7; 117 é 9×13, testa até 118
    r = fizz_buzz(118)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c15_r1():
    # [R1/normal] Intervalo maior com vários múltiplos de 11 e 13 contendo 7
    r = fizz_buzz(150)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c16_r1():
    # [R1/normal] Valor de n que resulta em zero contagens após um intervalo com múltiplos sem 7
    r = fizz_buzz(20)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c17_r1():
    # [R1/normal] n pequeno e típico: 30
    r = fizz_buzz(30)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c18_r1():
    # [R1/normal] n = 200, intervalo moderado com diversos casos de contagem
    r = fizz_buzz(200)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c19_r1():
    # [R1/invalida] Entrada negativa: as regras não definem o comportamento; apenas verifica que a chamada é tratada (sem especificar retorno)
    r = fizz_buzz(-1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c21_r1():
    # [R1/normal] Passagem do argumento como keyword, mesma semântica do exemplo da docstring
    r = fizz_buzz(n=79)
    assert type(r).__name__ == 'int'
    assert r == 3
