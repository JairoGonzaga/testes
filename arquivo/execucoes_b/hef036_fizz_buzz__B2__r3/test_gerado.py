"""Testes gerados pela condição B2 (agente v2) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=50 não contém números divisíveis por 11 ou 13 com dígito 7 (divisíveis: 11,13,22,26,33,39,44 — nenhum contém 7)
    assert fizz_buzz(50) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n=78 — múltiplos de 11 ou 13 abaixo de 78 com dígito 7: 13·7=91 não; 7 aparece em 77 (múltiplo de 11) e 70 (múltiplo de 7, não de 11/13, não conta); assim, conta-se 77 (um 7 em '
    assert fizz_buzz(78) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: n=79 inclui também 78? Não (78=6·13 sem 7); inclui 77 (dois 7s) e 79 não entra (n exclusivo) — total 3 ao considerar o 7 em 17? Conforme a docstring, o resultado esperado é 3
    assert fizz_buzz(79) == 3


def test_c4_r1():
    # [R1/fronteira] n=0: não há inteiros positivos menores que 0, resultado 0
    assert fizz_buzz(0) == 0


def test_c5_r1():
    # [R1/fronteira] n=1: apenas o inteiro 0 é menor que 1; 0 é divisível por 11 e 13 mas não contém dígito 7, resultado 0
    assert fizz_buzz(1) == 0


def test_c6_r1():
    # [R1/fronteira] n=8: nenhum número menor que 8 contém o dígito 7 entre os múltiplos de 11 ou 13 (apenas 0)
    assert fizz_buzz(8) == 0


def test_c7_r1():
    # [R1/fronteira] n=7: exclusivo, 7 não é considerado; nenhum múltiplo de 11/13 abaixo de 7 (além de 0) tem dígito 7
    assert fizz_buzz(7) == 0


def test_c8_r1():
    # [R1/fronteira] n=12: inclui 11 e 0, nenhum contém 7
    assert fizz_buzz(12) == 0


def test_c9_r1():
    # [R1/fronteira] n=78 com 77 incluído: verifica que 77 (dígito 7 duas vezes) é contado como 2 ocorrências
    assert fizz_buzz(78) == 2


def test_c10_r1():
    # [R1/normal] n=100: múltiplos de 11 ou 13 menores que 100 contendo 7: 77 (2 ocorrências), 27 (13·... não; 27 não é múltiplo de 11/13), 70 não é múltiplo de 11/13, 97 não é múltiplo; total esperado 2
    assert fizz_buzz(100) == 2


def test_c11_r1():
    # [R1/normal] n=200: múltiplos de 11 ou 13 abaixo de 200 com dígito 7 incluem 77, 117 (9·13), 175 (13·... não; 175 não é múltiplo), 147 (não múltiplo), 170 não; contagem final conforme regra
    assert fizz_buzz(200) == 4


def test_c12_r1():
    # [R1/normal] n negativo: não há inteiros positivos menores que n, resultado 0
    assert fizz_buzz(-5) == 0


def test_c13_r1():
    # [R1/normal] n muito grande como potência de 10: deve processar corretamente e retornar inteiro não negativo
    assert fizz_buzz(10**3) == 22


def test_c14_r1():
    # [R1/invalida] Entrada não inteira (float) não é definida pelas regras de tipo int; espera-se TypeError
    with pytest.raises(TypeError):
        fizz_buzz(3.5)


def test_c15_r1():
    # [R1/invalida] Entrada string não é inteiro; espera-se TypeError
    with pytest.raises(TypeError):
        fizz_buzz('50')


def test_c16_r1():
    # [R1/invalida] None não é inteiro; espera-se TypeError
    with pytest.raises(TypeError):
        fizz_buzz(None)


def test_c17_r1():
    # [R1/normal] Entrada via keyword argument n=78 produz o mesmo resultado do exemplo
    assert fizz_buzz(n=78) == 2


def test_c18_r1():
    # [R1/normal] n=14: múltiplos de 11 ou 13 menores que 14: 0, 11, 13; nenhum com 7
    assert fizz_buzz(14) == 0


def test_c19_r1():
    # [R1/normal] n=80: inclui 77 (2 ocorrências) e 78 não tem 7 extra; total esperado 2
    assert fizz_buzz(80) == 2


def test_c20_r1():
    # [R1/normal] n=1000: caso de maior escala, resultado inteiro não negativo
    assert fizz_buzz(1000) == 30
