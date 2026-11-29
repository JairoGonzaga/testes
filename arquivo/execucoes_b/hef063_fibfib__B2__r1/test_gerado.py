"""Testes gerados pela condição B2 (agente v2) para hef063_fibfib."""

import math

import pytest

from alvo import fibfib


def test_c1_r1():
    # [R1/normal] fibfib(0) == 0 (caso base)
    assert fibfib(0) == 0


def test_c2_r1():
    # [R1/normal] fibfib(1) == 0 (caso base, exemplo da docstring)
    assert fibfib(1) == 0


def test_c3_r1():
    # [R1/normal] fibfib(2) == 1 (caso base)
    assert fibfib(2) == 1


def test_c4_r1():
    # [R1/normal] fibfib(3) == fibfib(2)+fibfib(1)+fibfib(0) = 1
    assert fibfib(3) == 1


def test_c5_r1():
    # [R1/normal] fibfib(4) == fibfib(3)+fibfib(2)+fibfib(1) = 2
    assert fibfib(4) == 2


def test_c6_r1():
    # [R1/normal] fibfib(5) == 4 (exemplo da docstring)
    assert fibfib(5) == 4


def test_c7_r1():
    # [R1/normal] fibfib(6) == fibfib(5)+fibfib(4)+fibfib(3) = 7
    assert fibfib(6) == 7


def test_c8_r1():
    # [R1/normal] fibfib(7) == fibfib(6)+fibfib(5)+fibfib(4) = 13
    assert fibfib(7) == 13


def test_c9_r1():
    # [R1/normal] fibfib(8) == 24 (exemplo da docstring)
    assert fibfib(8) == 24


def test_c10_r1():
    # [R1/normal] fibfib(9) == fibfib(8)+fibfib(7)+fibfib(6) = 44
    assert fibfib(9) == 44


def test_c11_r1():
    # [R1/normal] fibfib(10) == fibfib(9)+fibfib(8)+fibfib(7) = 81
    assert fibfib(10) == 81


def test_c12_r1():
    # [R1/normal] fibfib(11) == fibfib(10)+fibfib(9)+fibfib(8) = 149
    assert fibfib(11) == 149


def test_c13_r1():
    # [R1/normal] fibfib(12) == fibfib(11)+fibfib(10)+fibfib(9) = 274
    assert fibfib(12) == 274


def test_c14_r1():
    # [R1/normal] fibfib(14) == fibfib(13)+fibfib(12)+fibfib(11); fibfib(13)=504 -> 504+274+149 = 927
    assert fibfib(14) == 927


def test_c15_r1():
    # [R1/normal] Recorrência verificada em n=15: fibfib(15) == fibfib(14)+fibfib(13)+fibfib(12) = 1705
    assert fibfib(15) == 1705


def test_c16_r1():
    # [R1/fronteira] Valor-limite inferior do domínio não negativo: n=0 retorna o caso base 0 e não entra na recorrência
    assert fibfib(0) == 0


def test_c17_r1():
    # [R1/fronteira] Transição do caso base 1 para a recorrência: n=3 é o primeiro valor calculado pela soma dos três anteriores
    assert fibfib(3) == 1


def test_c18_r1():
    # [R1/normal] Entrada grande para verificar eficiência (n=20 não deve exceder tempo razoável)
    assert fibfib(20) == 66012


def test_c19_r1():
    # [R1/normal] Passagem do parâmetro por palavra-chave n=8 deve retornar o mesmo valor do exemplo
    assert fibfib(n=8) == 24


def test_c20_r1():
    # [R1/normal] Passagem do parâmetro por palavra-chave n=2 com caso base
    assert fibfib(n=2) == 1


def test_c21_r1():
    # [R1/normal] Valor de n=25 verifica a sequência em ordem de grandeza maior
    assert fibfib(25) == 1389537


def test_c22_r1():
    # [R1/invalida] Índice negativo não é definido pelas regras da sequência
    with pytest.raises(ValueError):
        fibfib(-1)
