"""Testes gerados pela condição B (agente) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Lista com uma string de dígitos mistos: conta os dígitos ímpares (1,3,5,7 -> 4) e substitui todos os 'i' do template pelo número de ímpares
    assert odd_count(['1234567']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Lista com duas strings: a saída deve ter um elemento por string de entrada, na mesma ordem, cada um com sua própria contagem de ímpares
    assert odd_count(['3', '11111111']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/fronteira] Lista vazia: sem strings de entrada, a saída deve ser uma lista vazia
    assert odd_count([]) == []


def test_c4_r1():
    # [R1/fronteira] String com apenas dígitos pares: nenhum ímpar, então a contagem é 0 e todos os 'i' são substituídos por 0
    assert odd_count(['24680']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c5_r1():
    # [R1/fronteira] String com um único dígito ímpar: contagem igual a 1
    assert odd_count(['7']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c6_r1():
    # [R1/fronteira] String com um único dígito par: contagem igual a 0
    assert odd_count(['8']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c7_r1():
    # [R1/fronteira] String vazia como elemento: não contém dígitos ímpares, a contagem é 0
    assert odd_count(['']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c8_r1():
    # [R1/fronteira] Contagem com dois dígitos (acima de 9): a substituição de todos os 'i' deve usar o número completo
    assert odd_count(['1111111111']) == ['the number of odd elements 10n the str10ng 10 of the 10nput.']
