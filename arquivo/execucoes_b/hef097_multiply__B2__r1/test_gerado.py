"""Testes gerados pela condição B2 (agente v2) para hef097_multiply."""

import math

import pytest

from alvo import multiply


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: unidades 8 e 2 geram 16
    assert multiply(148, 412) == 16


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: unidades 9 e 8 geram 72
    assert multiply(19, 28) == 72


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: unidade 0 em um dos operandos zera o produto
    assert multiply(2020, 1851) == 0


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com negativo: usa o algarismo das unidades 4 e 5 (módulo) gerando 20
    assert multiply(14, -15) == 20


def test_c5_r1():
    # [R1/normal] Ambos os números de um único algarismo
    assert multiply(3, 7) == 21


def test_c6_r1():
    # [R1/normal] Dois números com unidade 1 retornam 1
    assert multiply(11, 21) == 1


def test_c7_r1():
    # [R1/normal] Unidades 9 e 9 geram 81
    assert multiply(99, 9) == 81


def test_c8_r1():
    # [R1/normal] Apenas dezenas diferentes; unidades 5 e 5 geram 25
    assert multiply(125, 905) == 25


def test_c9_r1():
    # [R1/normal] Números grandes: apenas as unidades 3 e 4 importam, resultado 12
    assert multiply(123456783, 987654324) == 12


def test_c10_r1():
    # [R1/normal] Ambos os operandos negativos: unidades 2 e 3 geram 6
    assert multiply(-12, -13) == 6


def test_c11_r1():
    # [R1/normal] Primeiro operando negativo, segundo positivo com unidade 0 gera 0
    assert multiply(-10, 25) == 0


def test_c12_r1():
    # [R1/normal] Unidade 0 no primeiro operando com segundo não zero retorna 0
    assert multiply(70, 8) == 0


def test_c13_r1():
    # [R1/normal] Unidade 0 no segundo operando retorna 0 (simetria)
    assert multiply(7, 50) == 0


def test_c14_r1():
    # [R1/normal] Ambos com unidade 0 retornam 0
    assert multiply(30, 40) == 0


def test_c15_r1():
    # [R1/normal] Zero como operando inteiro retorna 0
    assert multiply(0, 5) == 0


def test_c16_r1():
    # [R1/fronteira] Unidade 1 e unidade 9 no limite inferior/superior de algarismos não nulos
    assert multiply(1, 9) == 9


def test_c17_r1():
    # [R1/fronteira] Unidade 9 com unidade 9 no limite superior gera 81
    assert multiply(9, 9) == 81


def test_c18_r1():
    # [R1/fronteira] Unidade 10 (dezena exata) com unidade 1 conta como unidade 0 e retorna 0
    assert multiply(10, 1) == 0


def test_c19_r1():
    # [R1/fronteira] Operando -1 (unidade 1) com operando 1 resulta em 1
    assert multiply(-1, 1) == 1


def test_c20_r1():
    # [R1/fronteira] Operando -10 (unidade 0) com -9 resulta em 0
    assert multiply(-10, -9) == 0


def test_c21_r1():
    # [R1/fronteira] Grande inteiro com unidade 0 e outro com unidade 9 retorna 0
    assert multiply(10**30, 9) == 0


def test_c22_r1():
    # [R1/invalida] Entrada não inteira: float não é inteiro e a entrada é assumida sempre válida; não se define comportamento, por isso não há asserção de exceção
    with pytest.raises(TypeError):
        multiply(2.5, 3)
