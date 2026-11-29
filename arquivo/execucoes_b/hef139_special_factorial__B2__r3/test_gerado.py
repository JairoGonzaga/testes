"""Testes gerados pela condição B2 (agente v2) para hef139_special_factorial."""

import math

import pytest

from alvo import special_factorial


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=4 gives 4!*3!*2!*1! = 24*6*2*1 = 288
    assert special_factorial(4) == 288


def test_c2_r1():
    # [R1/fronteira] Menor valor válido n=1: 1! = 1
    assert special_factorial(1) == 1


def test_c3_r1():
    # [R1/normal] n=2: 2!*1! = 2
    assert special_factorial(2) == 2


def test_c4_r1():
    # [R1/normal] n=3: 3!*2!*1! = 6*2*1 = 12
    assert special_factorial(3) == 12


def test_c5_r1():
    # [R1/normal] n=5: 5!*4!*3!*2!*1! = 120*24*6*2*1 = 34560
    assert special_factorial(5) == 34560


def test_c6_r1():
    # [R1/normal] n=6: 720*120*24*6*2*1 = 24883200
    assert special_factorial(6) == 24883200


def test_c7_r1():
    # [R1/normal] n=7: produto de k! para k=1..7 = 125411328000
    assert special_factorial(7) == 125411328000


def test_c8_r1():
    # [R1/normal] n=10: produto de k! para k=1..10 (valor exato calculado)
    assert special_factorial(10) == 1*2*6*24*120*720*5040*40320*362880*3628800


def test_c9_r1():
    # [R1/normal] n=8: produto de k! para k=1..8 (valor exato calculado)
    assert special_factorial(8) == 1*2*6*24*120*720*5040*40320


def test_c10_r1():
    # [R1/normal] n=9: produto de k! para k=1..9 (valor exato calculado)
    assert special_factorial(9) == 1*2*6*24*120*720*5040*40320*362880


def test_c11_r1():
    # [R1/normal] n=12: produto de k! para k=1..12, valor grande (valor exato calculado)
    assert special_factorial(12) == 1*2*6*24*120*720*5040*40320*362880*3628800*39916800*479001600


def test_c12_r1():
    # [R1/normal] Entrada inteira grande n=20 produz inteiro exato (sem perda de precisão)
    assert special_factorial(20) == 1*2*6*24*120*720*5040*40320*362880*3628800*39916800*479001600*6227020800*87178291200*1307674368000*20922789888000*355687428096000*6402373705728000*121645100408832000*2432902008176640000


def test_c13_r1():
    # [R1/normal] Resultado para n=4 é inteiro (288), não float
    assert special_factorial(4) == 288


def test_c14_r1():
    # [R1/fronteira] Logo acima do limite inferior: n=2 ainda é válido e diferente de n=1
    assert special_factorial(2) == 2


def test_c15_r1():
    # [R1/invalida] n=0 está fora da regra n > 0 (limite inferior excluído)
    with pytest.raises(ValueError):
        special_factorial(0)


def test_c16_r1():
    # [R1/invalida] n negativo está fora da regra n > 0
    with pytest.raises(ValueError):
        special_factorial(-1)


def test_c17_r1():
    # [R1/invalida] n negativo maior em módulo está fora da regra n > 0
    with pytest.raises(ValueError):
        special_factorial(-5)


def test_c18_r1():
    # [R1/invalida] Entrada não inteira (float) não é um inteiro conforme a especificação
    with pytest.raises(TypeError):
        special_factorial(2.5)


def test_c19_r1():
    # [R1/invalida] Entrada de tipo string não é inteiro
    with pytest.raises(TypeError):
        special_factorial('4')


def test_c20_r1():
    # [R1/invalida] Entrada None não é um inteiro
    with pytest.raises(TypeError):
        special_factorial(None)


def test_c21_r1():
    # [R1/invalida] Entrada de tipo lista não é inteiro
    with pytest.raises(TypeError):
        special_factorial([4])
