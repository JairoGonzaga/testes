"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Apenas depósitos positivos nunca deixam o saldo abaixo de zero
    r = below_zero([1, 2, 3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Saque que leva o saldo a valor negativo após depósitos
    r = below_zero([1, 2, -4, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Lista vazia: saldo inicial zero, nunca fica abaixo de zero
    r = below_zero([])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] Um único saque negativo leva o saldo imediatamente abaixo de zero
    r = below_zero([-1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] Um único depósito positivo mantém o saldo não negativo
    r = below_zero([5])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] Saldo cai abaixo de zero no meio da sequência e depois se recupera
    r = below_zero([5, -10, 20])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] Somente saques negativos: abaixo de zero na primeira operação
    r = below_zero([-3, -2, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] Saldo sobe e desce sem nunca ficar negativo
    r = below_zero([3, -2, 4, -5, 1])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Saldo negativo ocorre somente no último passo
    r = below_zero([2, 2, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Saldo chega a exatamente zero várias vezes sem ficar negativo
    r = below_zero([2, -2, 3, -3])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Saldo atinge exatamente zero e não é abaixo de zero
    r = below_zero([4, -4])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Saldo fica um centavo abaixo de zero (-1) ao final
    r = below_zero([4, -5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Zero como operação isolada não altera saldo, resultado False
    r = below_zero([0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] Zeros sucessivos mantêm saldo em zero, não abaixo
    r = below_zero([0, 0, 0])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/fronteira] Primeira operação é saque de valor 1: saldo cai a -1
    r = below_zero([-1, 5])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c16_r1():
    # [R1/fronteira] Saldo passa por zero e volta a ficar exatamente em zero no fim
    r = below_zero([1, -1, -1, 1, 1, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Saldo zera e o próximo saque de 1 o torna negativo
    r = below_zero([3, -3, -1])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Valores grandes positivos seguidos de saque que deixa saldo negativo
    r = below_zero([1000, 2000, -3500])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Lista longa de operações alternadas que termina acima de zero em todo o percurso
    r = below_zero([1, -1, 1, -1, 1, -1, 1, 2])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/normal] Negativo cedo é detectado mesmo com depósitos posteriores grandes
    r = below_zero([-1, 100, 100])
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] Operação unitária positiva grande sem queda abaixo de zero
    r = below_zero([999])
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] Depósitos seguidos de saque que deixa saldo exatamente igual ao depósito anterior
    r = below_zero([7, 3, -5, 2])
    assert type(r).__name__ == 'bool'
    assert r == False
