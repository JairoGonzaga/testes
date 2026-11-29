"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Apenas depósitos positivos; saldo nunca fica abaixo de zero
    r = below_zero([1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Saque que leva o saldo abaixo de zero no meio da sequência
    r = below_zero([1, 2, -4, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Primeira operação já é um saque, saldo fica negativo imediatamente
    r = below_zero([-1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/fronteira] Saldo chega exatamente a zero, sem ficar abaixo de zero
    r = below_zero([5, -5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] Saldo fica em -1, um centavo abaixo do limite
    r = below_zero([5, -6])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Saldo passa por zero várias vezes sem nunca ficar negativo
    r = below_zero([2, -2, 3, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Saldo fica negativo apenas na última operação
    r = below_zero([3, 3, -7])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/fronteira] Saldo fica negativo logo após zero, na segunda operação
    r = below_zero([4, -5, 10])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] Lista de um único depósito positivo
    r = below_zero([10])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] Saldo negativo que depois se recupera; ainda assim deve retornar True
    r = below_zero([1, -3, 10, 10])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Muitos depósitos seguidos seguidos de um saque grande que deixa o saldo negativo
    r = below_zero([1, 1, 1, 1, 1, -6])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/fronteira] Saques que zeram o saldo exatamente no final, sem cair abaixo
    r = below_zero([1, 1, 1, -1, -2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Saldo sempre crescente com valores grandes, nunca negativo
    r = below_zero([100, 200, 300])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Saque grande logo no início seguido de depósitos
    r = below_zero([-100, 50, 60])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Lista de um único saque de valor zero: saldo permanece em zero
    r = below_zero([0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Zeros consecutivos não alteram o saldo, que permanece em zero
    r = below_zero([0, 0, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Alternância de depósitos e saques que mantém saldo positivo
    r = below_zero([5, -2, 4, -3, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Saque que deixa o saldo negativo após vários depósitos
    r = below_zero([10, 10, 10, -35])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Saldo fica exatamente zero após vários movimentos, sem violação
    r = below_zero([3, -1, -1, -1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Sequência longa de operações positivas com um único saque final que não viola
    r = below_zero([1, 2, 3, 4, 5, -15])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] Saldo cai abaixo de zero após uma sequência de saques sucessivos
    r = below_zero([2, -1, -1, -1])
    assert type(r).__name__ == 'bool'
    assert r == True
