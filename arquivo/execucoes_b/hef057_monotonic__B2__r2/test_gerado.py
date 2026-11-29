"""Testes gerados pela condição B2 (agente v2) para hef057_monotonic."""

import math

import pytest

from alvo import monotonic


def test_c1_r1():
    # [R1/normal] Lista estritamente crescente retorna True (exemplo da docstring)
    assert monotonic([1, 2, 4, 20]) == True


def test_c2_r1():
    # [R1/normal] Lista com oscilação retorna False (exemplo da docstring)
    assert monotonic([1, 20, 4, 10]) == False


def test_c3_r1():
    # [R1/normal] Lista estritamente decrescente retorna True (exemplo da docstring)
    assert monotonic([4, 1, 0, -10]) == True


def test_c4_r1():
    # [R1/normal] Lista crescente com elementos repetidos (não estritamente crescente) retorna True
    assert monotonic([1, 1, 2, 3]) == True


def test_c5_r1():
    # [R1/normal] Lista decrescente com elementos repetidos retorna True
    assert monotonic([5, 5, 3, 3, 1]) == True


def test_c6_r1():
    # [R1/normal] Lista constante (todos iguais) é monotônica e retorna True
    assert monotonic([7, 7, 7, 7]) == True


def test_c7_r1():
    # [R1/normal] Lista com um único elemento é monotônica e retorna True
    assert monotonic([42]) == True


def test_c8_r1():
    # [R1/normal] Lista vazia é monotônica e retorna True
    assert monotonic([]) == True


def test_c9_r1():
    # [R1/normal] Lista com dois elementos crescentes retorna True
    assert monotonic([1, 2]) == True


def test_c10_r1():
    # [R1/normal] Lista com dois elementos decrescentes retorna True
    assert monotonic([2, 1]) == True


def test_c11_r1():
    # [R1/normal] Lista que sobe e depois desce retorna False
    assert monotonic([1, 3, 2]) == False


def test_c12_r1():
    # [R1/normal] Lista que desce e depois sobe retorna False
    assert monotonic([3, 1, 2]) == False


def test_c13_r1():
    # [R1/normal] Lista em que a única quebra ocorre no final retorna False
    assert monotonic([1, 2, 3, 4, 3]) == False


def test_c14_r1():
    # [R1/normal] Lista em que a única quebra ocorre no início retorna False
    assert monotonic([2, 1, 3, 4, 5]) == False


def test_c15_r1():
    # [R1/normal] Lista crescente com números negativos retorna True
    assert monotonic([-10, -5, 0, 5]) == True


def test_c16_r1():
    # [R1/normal] Lista com valores de ponto flutuante crescentes retorna True
    assert monotonic([0.1, 0.5, 1.25, 3.0]) == True


def test_c17_r1():
    # [R1/normal] Lista com pequena oscilação no meio de um padrão crescente retorna False
    assert monotonic([1, 2, 3, 2.9, 5]) == False


def test_c18_r1():
    # [R1/fronteira] Par iguais no meio de sequência crescente: continua monotônica (limite de igualdade inclusivo)
    assert monotonic([1, 2, 2, 2, 9]) == True


def test_c19_r1():
    # [R1/fronteira] Par iguais no meio de sequência decrescente: continua monotônica
    assert monotonic([9, 4, 4, 1]) == True


def test_c20_r1():
    # [R1/fronteira] Diferença mínima de 1 em uma ordem crescente: ainda monotônica
    assert monotonic([10, 11, 12]) == True


def test_c21_r1():
    # [R1/fronteira] Quebra mínima (apenas um par invertido ao final) retorna False
    assert monotonic([1, 2, 3, 4, 4.0, 3.9]) == False


def test_c22_r1():
    # [R1/normal] Lista com números grandes crescentes retorna True
    assert monotonic([10, 100, 1000, 10000]) == True


def test_c23_r1():
    # [R1/normal] Lista de tamanho grande estritamente decrescente retorna True
    assert monotonic([100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90]) == True


def test_c24_r1():
    # [R1/normal] Lista de tamanho grande com uma quebra no meio retorna False
    assert monotonic([1, 2, 3, 4, 5, 6, 7, 3, 8, 9, 10]) == False
