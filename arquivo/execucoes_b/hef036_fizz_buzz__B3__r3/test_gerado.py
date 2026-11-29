"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhum inteiro abaixo de 50 divisível por 11 ou 13 contém o dígito 7
    r = fizz_buzz(50)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 77 (divisível por 11) e 70 contribuem com dígitos 7 abaixo de 78
    r = fizz_buzz(78)
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: inclui o 78, que contém dois 7, mais o 77 já contado
    r = fizz_buzz(79)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c4_r1():
    # [R1/fronteira] n=0: não há inteiros positivos menores que 0, resultado deve ser 0
    r = fizz_buzz(0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c5_r1():
    # [R1/fronteira] n=1: único inteiro menor que 1 é 0 (divisível por 11 e 13) sem dígito 7
    r = fizz_buzz(1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c6_r1():
    # [R1/fronteira] n=7: intervalo [0..6], nenhum múltiplo de 11 ou 13 contém 7
    r = fizz_buzz(7)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c7_r1():
    # [R1/fronteira] n=8: inclui o 7? 7 não é múltiplo de 11 ou 13, resultado deve permanecer 0
    r = fizz_buzz(8)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/fronteira] n=11: intervalo termina em 10; 0 é múltiplo sem 7, resultado 0
    r = fizz_buzz(11)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/fronteira] n=12: inclui o 11 (múltiplo de 11) que não contém 7, resultado 0
    r = fizz_buzz(12)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] n=13: inclui o 13 (múltiplo de 13) sem 7 e 0, 11, resultado 0
    r = fizz_buzz(13)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/fronteira] n=14: 13 é válido mas não contém 7; resultado 0
    r = fizz_buzz(14)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c12_r1():
    # [R1/fronteira] n=78 excluído: confirma que 77 é o último candidato; resultado 1 ao incluir até 77
    r = fizz_buzz(77)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c13_r1():
    # [R1/normal] n=70: candidatos 0..69; 70 não entra, 65 (13*5) e 52 não têm 7; resultado 0
    r = fizz_buzz(70)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/normal] n=72: inclui o 70? 70 é múltiplo de 13? Não, 70 não é; verifica contagem de 7 em 0..71
    r = fizz_buzz(72)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/normal] n=100: intervalo amplo com múltiplos de 11 e 13 contendo 7 (como 77, 70, 87, 91?)
    r = fizz_buzz(100)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c16_r1():
    # [R1/normal] n=150: contagem de dígitos 7 entre múltiplos de 11 ou 13 abaixo de 150
    r = fizz_buzz(150)
    assert type(r).__name__ == 'int'
    assert r == 4


def test_c17_r1():
    # [R1/normal] n=200: intervalo maior com dezenas e centenas, verifica somatório de ocorrências
    r = fizz_buzz(200)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c18_r1():
    # [R1/fronteira] n=-1: nenhum inteiro não negativo abaixo de -1 válido; comportamento conforme regras (resultado 0)
    r = fizz_buzz(-1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/invalida] n negativo: as regras não definem resultado além de contagem vazia, portanto 0
    r = fizz_buzz(-10)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c20_r1():
    # [R1/normal] n=1000: intervalo grande para confirmar contagem de dígitos 7 em múltiplos de 11 ou 13
    r = fizz_buzz(1000)
    assert type(r).__name__ == 'int'
    assert r == 47
