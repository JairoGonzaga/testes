"""Testes gerados pela condição B2 (agente v2) para hef128_prod_signs."""

import math

import pytest

from alvo import prod_signs


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: magnitudes somadas multiplicadas pelo produto dos sinais, com sinal negativo ímpar
    assert prod_signs([1, 2, 2, -4]) == -9


def test_c2_r1():
    # [R1/normal] Zero no array torna o produto dos sinais igual a 0, portanto o retorno é 0
    assert prod_signs([0, 1]) == 0


def test_c3_r1():
    # [R1/invalida] Array vazio deve retornar None conforme a regra
    assert prod_signs([]) == None


def test_c4_r1():
    # [R1/normal] Todos os números positivos: produto dos sinais é 1, retorno é a soma das magnitudes
    assert prod_signs([1, 2, 3]) == 6


def test_c5_r1():
    # [R1/normal] Um único número positivo: sinal 1, retorno igual à magnitude
    assert prod_signs([5]) == 5


def test_c6_r1():
    # [R1/normal] Um único número negativo: sinal -1, retorno é o oposto da magnitude
    assert prod_signs([-5]) == -5


def test_c7_r1():
    # [R1/normal] Dois negativos: número par de sinais -1 produz produto positivo
    assert prod_signs([-1, -2]) == 3


def test_c8_r1():
    # [R1/normal] Três negativos: número ímpar de sinais -1 produz produto negativo
    assert prod_signs([-1, -2, -3]) == -6


def test_c9_r1():
    # [R1/normal] Mistura de positivos e negativos com número par de negativos
    assert prod_signs([3, -4, 2, -1]) == 10


def test_c10_r1():
    # [R1/normal] Mistura com número ímpar de negativos produz retorno negativo
    assert prod_signs([3, -4, 2]) == -9


def test_c11_r1():
    # [R1/fronteira] Zero isolado: produto dos sinais é 0, retorno 0
    assert prod_signs([0]) == 0


def test_c12_r1():
    # [R1/fronteira] Múltiplos zeros com números não nulos: retorno 0
    assert prod_signs([0, -3, 0, 7]) == 0


def test_c13_r1():
    # [R1/fronteira] Zero com negativos: presença de zero anula o produto, retorno 0
    assert prod_signs([-2, 0, -5]) == 0


def test_c14_r1():
    # [R1/normal] Array de zeros: soma das magnitudes é 0, retorno 0
    assert prod_signs([0, 0, 0]) == 0


def test_c15_r1():
    # [R1/fronteira] Valor 1 e -1 isolados: magnitude 1 com sinal correspondente
    assert prod_signs([-1]) == -1


def test_c16_r1():
    # [R1/fronteira] Par 1 e -1: produto dos sinais -1, soma das magnitudes 2, retorno -2
    assert prod_signs([1, -1]) == -2


def test_c17_r1():
    # [R1/normal] Magnitudes grandes com sinais positivos
    assert prod_signs([1000, 2000]) == 3000


def test_c18_r1():
    # [R1/normal] Magnitudes grandes com número ímpar de negativos
    assert prod_signs([1000, -2000, 3000]) == -6000


def test_c19_r1():
    # [R1/normal] Quatro negativos: sinal positivo, retorno soma das magnitudes
    assert prod_signs([-1, -1, -1, -1]) == 4


def test_c20_r1():
    # [R1/normal] Cinco negativos e um positivo: sinal negativo com magnitudes variadas
    assert prod_signs([-2, -3, -4, -5, -6, 7]) == -27


def test_c21_r1():
    # [R1/normal] Array com um elemento zero e outros negativos e positivos, testando que zero prevalece
    assert prod_signs([10, -10, 0, 5, -5]) == 0


def test_c22_r1():
    # [R1/normal] Ordem dos elementos não altera o resultado
    assert prod_signs([-4, 2, 2, 1]) == -9
