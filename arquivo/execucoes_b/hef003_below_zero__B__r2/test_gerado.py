"""Testes gerados pela condição B (agente) para hef003_below_zero."""

import math

import pytest

from alvo import below_zero


def test_c1_r1():
    # [R1/normal] Somente depósitos positivos: o saldo nunca fica abaixo de zero, deve retornar False
    assert below_zero([1, 2, 3]) == False


def test_c2_r1():
    # [R1/normal] Saldo cai abaixo de zero após um saque maior que o saldo acumulado, deve retornar True
    assert below_zero([1, 2, -4, 5]) == True


def test_c3_r1():
    # [R1/normal] Lista vazia: a conta começa com saldo zero e nenhuma operação ocorre, deve retornar False
    assert below_zero([]) == False


def test_c4_r1():
    # [R1/fronteira] Saldo chega exatamente a zero, sem ficar abaixo de zero, deve retornar False
    assert below_zero([5, -5]) == False


def test_c5_r1():
    # [R1/fronteira] Saldo fica em -1 (imediatamente abaixo de zero) após a primeira operação, deve retornar True
    assert below_zero([-1]) == True


def test_c6_r1():
    # [R1/fronteira] Saldo passa por zero e volta a positivo sem nunca ficar abaixo de zero, deve retornar False
    assert below_zero([3, -3, 2, -1]) == False


def test_c7_r1():
    # [R1/normal] Saldo fica abaixo de zero no meio da sequência e depois se recupera; a regra exige retornar True assim que ocorrer a primeira queda abaixo de zero
    assert below_zero([1, -2, 5, 1]) == True


def test_c8_r1():
    # [R1/normal] Única operação de saque de valor negativo isolado a partir de saldo zero, deve retornar True
    assert below_zero([-10]) == True
