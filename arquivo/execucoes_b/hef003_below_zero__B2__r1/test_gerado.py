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
    # [R1/normal] Lista vazia: saldo inicial zero, nunca fica abaixo de zero
    assert below_zero([]) == False


def test_c4_r1():
    # [R1/normal] Primeira operação é retirada, saldo cai imediatamente abaixo de zero
    assert below_zero([-1]) == True


def test_c5_r1():
    # [R1/normal] Retirada que leva o saldo exatamente a zero não é 'abaixo de zero'
    assert below_zero([5, -5]) == False


def test_c6_r1():
    # [R1/fronteira] Saldo chega a zero e em seguida fica abaixo de zero com retirada de 1
    assert below_zero([5, -5, -1]) == True


def test_c7_r1():
    # [R1/fronteira] Saldo em zero com depósito de 1 apenas após zerar não dispara
    assert below_zero([3, -3, 1]) == False


def test_c8_r1():
    # [R1/fronteira] Saldo de 1 seguido de retirada de 2 cai para -1
    assert below_zero([1, -2]) == True


def test_c9_r1():
    # [R1/fronteira] Saldo de 1 seguido de retirada de 1 chega a zero, sem ficar abaixo
    assert below_zero([1, -1]) == False


def test_c10_r1():
    # [R1/normal] Única operação de depósito positivo grande
    assert below_zero([1000]) == False


def test_c11_r1():
    # [R1/normal] Única operação de zero não altera saldo, não fica abaixo de zero
    assert below_zero([0]) == False


def test_c12_r1():
    # [R1/normal] Sequência de zeros não fica abaixo de zero
    assert below_zero([0, 0, 0]) == False


def test_c13_r1():
    # [R1/normal] Saldo cai abaixo de zero no meio da sequência e permanece lá
    assert below_zero([10, -20, 5, 5]) == True


def test_c14_r1():
    # [R1/normal] Depósitos e retiradas alternadas sempre com saldo não negativo
    assert below_zero([10, -5, 3, -8, 2, 1]) == False


def test_c15_r1():
    # [R1/normal] Saldo fica negativo somente no final da sequência
    assert below_zero([4, 4, 4, -13]) == True


def test_c16_r1():
    # [R1/normal] Múltiplas retiradas que consomem o saldo sem ultrapassá-lo
    assert below_zero([7, -2, -2, -3]) == False


def test_c17_r1():
    # [R1/normal] Retiradas somente, saldo cai abaixo de zero na primeira
    assert below_zero([-5, -5, -5]) == True


def test_c18_r1():
    # [R1/normal] Lista longa de depósitos positivos sem retirada
    assert below_zero([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == False


def test_c19_r1():
    # [R1/normal] Saldo passa por zero, sobe e só depois cai abaixo de zero
    assert below_zero([2, -2, 3, -4]) == True


def test_c20_r1():
    # [R1/normal] Valores grandes que não geram saldo negativo
    assert below_zero([1000000, -999999, -1]) == False


def test_c21_r1():
    # [R1/normal] Valores grandes que geram saldo negativo
    assert below_zero([1000000, -1000001]) == True


def test_c22_r1():
    # [R1/normal] Operação negativa única grande que zera e ultrapassa o saldo inicial
    assert below_zero([-100, 50, 50]) == True
