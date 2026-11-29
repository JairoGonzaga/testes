"""Testes gerados pela condição B (agente) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhum múltiplo de 11 ou 13 abaixo de 50 contém o dígito 7
    assert fizz_buzz(50) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 77 (múltiplo de 11, contém 7 duas vezes) e 70 (múltiplo de 7 mas não de 11/13) -> apenas 77 conta, com 2 ocorrências do dígito 7
    assert fizz_buzz(78) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: inclui 78 (múltiplo de 13, contém 7) além de 77 (duas ocorrências), totalizando 3
    assert fizz_buzz(79) == 3


def test_c4_r1():
    # [R1/fronteira] n = 0: não há inteiros positivos menores que 0, retorno deve ser 0
    assert fizz_buzz(0) == 0


def test_c5_r1():
    # [R1/fronteira] n = 1: o único inteiro não negativo menor que 1 é 0, divisível por 11 e 13 mas sem dígito 7, retorno 0
    assert fizz_buzz(1) == 0


def test_c6_r1():
    # [R1/fronteira] n = 7: inteiros menores que 7 não incluem múltiplos de 11 ou 13 com dígito 7 (apenas 0), retorno 0
    assert fizz_buzz(7) == 0


def test_c7_r1():
    # [R1/fronteira] n = 8: 7 não é múltiplo de 11 nem de 13, retorno 0
    assert fizz_buzz(8) == 0


def test_c8_r1():
    # [R1/fronteira] n = 78: 78 não é incluído (estritamente menor que n), mas 77 é, retorno 2
    assert fizz_buzz(78) == 2


def test_c9_r1():
    # [R1/fronteira] n = 79: 78 é incluído (menor que 79), somando 1 ao total de 2 de 77, retorno 3
    assert fizz_buzz(79) == 3


def test_c10_r1():
    # [R1/normal] Múltiplo de 13 com dígito 7 isolado: 91 (contém 9 e 1) não conta; 117 (múltiplo de 13, contém 7 uma vez) deve ser contado. Para n=118 espera-se 3 (77 com 2 + 117 com 1)
    assert fizz_buzz(118) == 3


def test_c11_r1():
    # [R1/normal] Número de múltiplo de 11 com dígito 7 não deve ser contado quando n é menor ou igual a ele: para n=77 o 77 é excluído, retorno 0
    assert fizz_buzz(77) == 0


def test_c12_r1():
    # [R1/normal] Múltiplos de 11 ou 13 com dígito 7 são contados mesmo sem ser primos entre si: 143 = 11*13 não contém 7, mas 247 (13*19) não é alvo; verificação combinada para n=200 com 77, 78, 117, 147 (múltiplo de
    assert fizz_buzz(200) == 4


def test_c13_r1():
    # [R1/invalida] Entrada negativa: a regra não define comportamento para n negativo, portanto não deve ser testada como exceção específica
    assert fizz_buzz(-1) == 0
