"""Testes gerados pela condição B (agente) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Somente depósitos positivos nunca deixam o saldo abaixo de zero; deve retornar False (exemplo da docstring)
    assert below_zero([1, 2, 3]) == False


def test_c2_r1():
    # [R1/normal] Saldo cai abaixo de zero após um saque maior que o saldo acumulado; deve retornar True (exemplo da docstring)
    assert below_zero([1, 2, -4, 5]) == True


def test_c3_r1():
    # [R1/normal] Lista vazia: saldo inicial é zero e nunca fica abaixo de zero; deve retornar False
    assert below_zero([]) == False


def test_c4_r1():
    # [R1/fronteira] Saldo chega exatamente a zero sem ficar abaixo; deve retornar False
    assert below_zero([1, -1]) == False


def test_c5_r1():
    # [R1/fronteira] Saldo fica em -1, o menor valor abaixo de zero; deve retornar True
    assert below_zero([1, -2]) == True


def test_c6_r1():
    # [R1/fronteira] Primeira operação é um saque que deixa o saldo negativo imediatamente; deve retornar True
    assert below_zero([-1]) == True


def test_c7_r1():
    # [R1/normal] Saldo fica negativo temporariamente e volta a ficar positivo ao final; a regra exige retornar True assim que o saldo cair abaixo de zero em qualquer ponto
    assert below_zero([5, -6, 10]) == True


def test_c8_r1():
    # [R1/normal] Saldo permanece sempre não negativo com vários depósitos e saques que não ultrapassam o saldo; deve retornar False
    assert below_zero([10, -3, -3, 2, -6]) == False


def test_c9_r1():
    # [R1/fronteira] Operação de valor zero não altera o saldo, que permanece em zero; deve retornar False
    assert below_zero([0, 0, 0]) == False
