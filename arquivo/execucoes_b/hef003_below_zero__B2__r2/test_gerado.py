"""Testes gerados pela condição B2 (agente v2) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Lista de depósitos apenas, saldo sempre positivo; deve retornar False
    assert below_zero([1, 2, 3]) == False


def test_c2_r1():
    # [R1/normal] Saque deixa saldo negativo no meio da sequência; deve retornar True
    assert below_zero([1, 2, -4, 5]) == True


def test_c3_r1():
    # [R1/normal] Lista vazia: saldo inicial zero, nunca fica abaixo de zero; deve retornar False
    assert below_zero([]) == False


def test_c4_r1():
    # [R1/normal] Primeira operação é um saque que deixa o saldo negativo; deve retornar True
    assert below_zero([-1]) == True


def test_c5_r1():
    # [R1/normal] Saldo fica negativo apenas no último passo; deve retornar True
    assert below_zero([5, 3, -9]) == True


def test_c6_r1():
    # [R1/normal] Saques que levam o saldo a exatamente zero e depois mantêm zero sem ir abaixo; deve retornar False
    assert below_zero([5, -5, 0, 0]) == False


def test_c7_r1():
    # [R1/normal] Saldo oscila mas nunca fica abaixo de zero; deve retornar False
    assert below_zero([10, -3, -3, -3, 2, -2]) == False


def test_c8_r1():
    # [R1/normal] Saldo recupera-se após ter ficado negativo; a detecção deve ser True já no ponto em que cai abaixo de zero
    assert below_zero([1, -2, 10, 10]) == True


def test_c9_r1():
    # [R1/normal] Muitos depósitos seguidos seguidos de um saque grande que faz o saldo negativo; deve retornar True
    assert below_zero([100, 200, 300, -601]) == True


def test_c10_r1():
    # [R1/normal] Muitos saques pequenos que acumulam saldo negativo; deve retornar True
    assert below_zero([-1, -1, -1, -1]) == True


def test_c11_r1():
    # [R1/fronteira] Saldo atinge exatamente zero após a última operação (limite inferior, não abaixo de zero); deve retornar False
    assert below_zero([3, -3]) == False


def test_c12_r1():
    # [R1/fronteira] Saldo fica exatamente -1 (um abaixo do limite zero); deve retornar True
    assert below_zero([3, -4]) == True


def test_c13_r1():
    # [R1/fronteira] Operação zero não altera saldo inicial de zero; deve retornar False
    assert below_zero([0]) == False


def test_c14_r1():
    # [R1/fronteira] Sequência de zeros mantém saldo em zero; deve retornar False
    assert below_zero([0, 0, 0]) == False


def test_c15_r1():
    # [R1/fronteira] Saldo cai para -1 logo na primeira operação; deve retornar True
    assert below_zero([-1, 5, 5]) == True


def test_c16_r1():
    # [R1/fronteira] Saldo passa por zero exatamente duas vezes sem cair abaixo; deve retornar False
    assert below_zero([2, -2, 1, -1]) == False


def test_c17_r1():
    # [R1/normal] Valores grandes positivos sem saldo negativo; deve retornar False
    assert below_zero([1000000, 2000000, -500000]) == False


def test_c18_r1():
    # [R1/normal] Valores grandes negativos que levam o saldo abaixo de zero; deve retornar True
    assert below_zero([1000000, -1000001]) == True


def test_c19_r1():
    # [R1/normal] Lista com um único depósito positivo; deve retornar False
    assert below_zero([7]) == False


def test_c20_r1():
    # [R1/normal] Saldo fica negativo após várias operações intermediárias e não se recupera ao final; deve retornar True
    assert below_zero([4, -6, 1, 1, -1]) == True


def test_c21_r1():
    # [R1/normal] Sequência longa de depósitos sempre positivos; deve retornar False
    assert below_zero([1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == False


def test_c22_r1():
    # [R1/normal] Saque que zera o saldo seguido de outro saque que o deixa negativo; deve retornar True
    assert below_zero([10, -10, -1]) == True
