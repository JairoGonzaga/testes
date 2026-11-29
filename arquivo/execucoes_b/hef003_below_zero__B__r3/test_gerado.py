"""Testes gerados pela condição B (agente) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Somente depósitos positivos nunca deixam o saldo abaixo de zero: deve retornar False
    assert below_zero([1, 2, 3]) == False


def test_c2_r1():
    # [R1/normal] Saque que leva o saldo para valor negativo em um ponto intermediário: deve retornar True
    assert below_zero([1, 2, -4, 5]) == True


def test_c3_r1():
    # [R1/normal] Lista vazia: saldo inicial é zero e nenhuma operação é feita, portanto nunca fica abaixo de zero
    assert below_zero([]) == False


def test_c4_r1():
    # [R1/fronteira] Saldo chega exatamente a zero após o saque: não está abaixo de zero, deve retornar False
    assert below_zero([5, -5]) == False


def test_c5_r1():
    # [R1/fronteira] Saldo fica em -1 logo após o saque (menor passo abaixo de zero): deve retornar True
    assert below_zero([5, -6]) == True


def test_c6_r1():
    # [R1/fronteira] Primeira operação é um saque que deixa o saldo negativo imediatamente: deve retornar True
    assert below_zero([-1]) == True


def test_c7_r1():
    # [R1/fronteira] Primeira operação é zero: saldo continua zero, não abaixo de zero, deve retornar False
    assert below_zero([0]) == False


def test_c8_r1():
    # [R1/normal] Saldo fica negativo e depois volta a positivo; a regra exige apenas que em algum ponto fique abaixo de zero, então deve retornar True
    assert below_zero([10, -15, 20]) == True


def test_c9_r1():
    # [R1/normal] Sequência de saques que sempre mantém saldo não negativo até o fim: deve retornar False
    assert below_zero([10, -3, -3, -4]) == False
