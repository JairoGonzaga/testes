"""Testes gerados pela condição B2 (agente v2) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Lista de depósitos somente positivos nunca fica abaixo de zero
    assert below_zero([1, 2, 3]) == False


def test_c2_r1():
    # [R1/normal] Saldo fica negativo após retirada maior que o saldo acumulado
    assert below_zero([1, 2, -4, 5]) == True


def test_c3_r1():
    # [R1/normal] Lista vazia: saldo inicial zero nunca fica abaixo de zero
    assert below_zero([]) == False


def test_c4_r1():
    # [R1/normal] Primeira operação é retirada: saldo fica negativo imediatamente
    assert below_zero([-1]) == True


def test_c5_r1():
    # [R1/normal] Apenas uma operação de depósito positivo
    assert below_zero([5]) == False


def test_c6_r1():
    # [R1/normal] Saldo cai abaixo de zero apenas na última operação
    assert below_zero([10, -5, -5, -1]) == True


def test_c7_r1():
    # [R1/normal] Saldo oscila mas nunca fica abaixo de zero
    assert below_zero([5, -3, 2, -4, 6, -6]) == False


def test_c8_r1():
    # [R1/normal] Saldo fica negativo no meio da sequência e se recupera depois; ainda deve retornar True
    assert below_zero([3, -5, 10, 1]) == True


def test_c9_r1():
    # [R1/normal] Muitas operações positivas seguidas de uma retirada que zera exatamente o saldo, sem ficar negativo
    assert below_zero([4, 4, 4, -12]) == False


def test_c10_r1():
    # [R1/normal] Retiradas consecutivas acumulam e levam o saldo abaixo de zero
    assert below_zero([10, -4, -4, -4]) == True


def test_c11_r1():
    # [R1/fronteira] Saldo chega exatamente a zero (limite inferior permitido): não é 'abaixo de zero'
    assert below_zero([5, -5]) == False


def test_c12_r1():
    # [R1/fronteira] Saldo chega a -1, um centavo abaixo do limite: deve retornar True
    assert below_zero([5, -6]) == True


def test_c13_r1():
    # [R1/fronteira] Saldo passa por zero exatamente no limite e permanece em zero nas operações seguintes com valor zero
    assert below_zero([2, -2, 0, 0]) == False


def test_c14_r1():
    # [R1/fronteira] Operação zero como primeira operação não altera o saldo, que permanece em zero
    assert below_zero([0, 0, 0]) == False


def test_c15_r1():
    # [R1/fronteira] Saldo zero seguido de retirada de 1 deve retornar True
    assert below_zero([0, -1]) == True


def test_c16_r1():
    # [R1/fronteira] Retirada zero no início com saldo zero não deve disparar True
    assert below_zero([0]) == False


def test_c17_r1():
    # [R1/normal] Valores grandes: saldo fica negativo após grande retirada
    assert below_zero([1000000, -1000001]) == True


def test_c18_r1():
    # [R1/normal] Valores grandes sem ficar negativo
    assert below_zero([1000000, -999999, -1]) == False


def test_c19_r1():
    # [R1/normal] Lista longa de depósitos seguida de retiradas que zeram o saldo sem ultrapassá-lo
    assert below_zero([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -10]) == False


def test_c20_r1():
    # [R1/normal] Lista longa cujo saldo fica negativo pela primeira vez apenas perto do fim
    assert below_zero([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -11]) == True


def test_c21_r1():
    # [R1/normal] Saldo negativo causado por uma única retirada muito grande no início
    assert below_zero([-100, 50, 50]) == True
