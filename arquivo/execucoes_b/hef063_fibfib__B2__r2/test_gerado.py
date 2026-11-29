"""Testes gerados pela condição B2 (agente v2) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/normal] fibfib(0) deve ser 0 (caso base definido na regra)
    assert fibfib(0) == 0


def test_c2_r1():
    # [R1/normal] fibfib(1) deve ser 0 (caso base definido na regra e exemplo da docstring)
    assert fibfib(1) == 0


def test_c3_r1():
    # [R1/normal] fibfib(2) deve ser 1 (caso base definido na regra)
    assert fibfib(2) == 1


def test_c4_r1():
    # [R1/normal] fibfib(3) = fibfib(2)+fibfib(1)+fibfib(0) = 1+0+0 = 1
    assert fibfib(3) == 1


def test_c5_r1():
    # [R1/normal] fibfib(4) = fibfib(3)+fibfib(2)+fibfib(1) = 1+1+0 = 2
    assert fibfib(4) == 2


def test_c6_r1():
    # [R1/normal] fibfib(5) = 2+1+1 = 4, conforme exemplo da docstring
    assert fibfib(5) == 4


def test_c7_r1():
    # [R1/normal] fibfib(6) = 4+2+1 = 7 aplicando a recorrência
    assert fibfib(6) == 7


def test_c8_r1():
    # [R1/normal] fibfib(7) = 7+4+2 = 13 aplicando a recorrência
    assert fibfib(7) == 13


def test_c9_r1():
    # [R1/normal] fibfib(8) = 13+7+4 = 24, conforme exemplo da docstring
    assert fibfib(8) == 24


def test_c10_r1():
    # [R1/normal] fibfib(9) = 24+13+7 = 44 aplicando a recorrência
    assert fibfib(9) == 44


def test_c11_r1():
    # [R1/normal] fibfib(10) = 44+24+13 = 81 aplicando a recorrência
    assert fibfib(10) == 81


def test_c12_r1():
    # [R1/normal] fibfib(11) = 81+44+24 = 149 aplicando a recorrência
    assert fibfib(11) == 149


def test_c13_r1():
    # [R1/normal] fibfib(12) = 149+81+44 = 274 aplicando a recorrência
    assert fibfib(12) == 274


def test_c14_r1():
    # [R1/normal] fibfib(15) pela recorrência: sequência 0,0,1,1,2,4,7,13,24,44,81,149,274,504,927,1705 -> fibfib(15)=1705
    assert fibfib(15) == 1705


def test_c15_r1():
    # [R1/fronteira] Fronteira inferior do domínio: n=0 com resultado do caso base
    assert fibfib(0) == 0


def test_c16_r1():
    # [R1/fronteira] Transição do primeiro caso recursivo: n=3 é o primeiro valor que usa a recorrência completa
    assert fibfib(3) == 1


def test_c17_r1():
    # [R1/normal] Verifica a identidade da recorrência para n=20 a partir dos valores da sequência: fibfib(20)=fibfib(19)+fibfib(18)+fibfib(17)
    assert fibfib(20) == (0+0+0) + 0 + 0


def test_c18_r1():
    # [R1/normal] Valor de fibfib(20) pela recorrência a partir da sequência conhecida
    assert fibfib(20) == 31529


def test_c19_r1():
    # [R1/normal] Valor de fibfib(10) reconfirmando a recorrência a partir de n=7
    assert fibfib(10) == 81


def test_c20_r1():
    # [R1/normal] Valor de fibfib(14) pela recorrência: fibfib(14)=fibfib(13)+fibfib(12)+fibfib(11) = 504+274+149 = 927
    assert fibfib(14) == 927


def test_c21_r1():
    # [R1/normal] Valor de fibfib(13) pela recorrência: fibfib(13)=fibfib(12)+fibfib(11)+fibfib(10) = 274+149+81 = 504
    assert fibfib(13) == 504
