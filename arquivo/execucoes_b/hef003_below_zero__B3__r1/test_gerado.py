"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Somente depósitos positivos; saldo nunca fica negativo
    r = below_zero([1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Saldo cai abaixo de zero após saque no meio da sequência
    r = below_zero([1, 2, -4, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Primeira operação já é um saque, saldo fica negativo imediatamente
    r = below_zero([-1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Saque que deixa o saldo exatamente em zero não é abaixo de zero
    r = below_zero([5, -5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] Saldo chega a zero e só depois cai para -1 com novo saque
    r = below_zero([5, -5, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Saldo fica em -1 logo após o primeiro saque
    r = below_zero([0, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] Saldo permanece em zero com operação zero
    r = below_zero([0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Saldo chega a zero exatamente no final, sem ir abaixo
    r = below_zero([3, 2, -5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Saldo vai a -1 no último elemento da lista
    r = below_zero([3, 2, -6])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Saques sucessivos que levam o saldo para negativo e permanecem assim
    r = below_zero([10, -3, -4, -5, 2])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Saldo oscila: vai abaixo de zero, recupera e nunca mais cai
    r = below_zero([2, -3, 4, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Saldo oscila entre positivo e zero sem nunca ficar negativo
    r = below_zero([4, -4, 3, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Lista única positiva, nunca abaixo de zero
    r = below_zero([7])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Muitos depósitos seguidos de um único saque grande que deixa saldo negativo
    r = below_zero([1, 1, 1, 1, 1, -6])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Saldo negativo logo no início, seguido de depósitos que não recuperam
    r = below_zero([-2, 1, 1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/normal] Sequência de saques que sempre mantém saldo não-negativo até o zero
    r = below_zero([3, -1, -1, -1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] Saldo negativo com valor -1 ao final, após depósito que não recupera
    r = below_zero([1, -2, 0])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Grandes depósitos seguidos de grande saque sem ficar negativo
    r = below_zero([100, 200, -300])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Grandes valores que levam saldo abaixo de zero
    r = below_zero([100, -200, 50])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/fronteira] Lista vazia: saldo inicial zero, nenhuma operação, não fica abaixo de zero
    r = below_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/normal] Depósitos e saques alternados que mantêm saldo positivo
    r = below_zero([5, -2, 3, -4, 6])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] Saldo fica negativo pela primeira vez após várias operações positivas
    r = below_zero([1, 1, 1, 1, -5, 2])
    assert type(r).__name__ == 'bool'
    assert r == True
