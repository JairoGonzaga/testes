"""Testes gerados pela condição B (agente) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Lista com um único elemento de dígitos mistos: conta os dígitos ímpares (1,3,5,7 = 4) e substitui todos os 'i' do template pelo número 4
    assert odd_count(['1234567']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Lista com dois elementos: cada posição gera sua própria string, com a contagem de ímpares de cada entrada correspondente (1 ímpar em '3'; 8 em '11111111')
    assert odd_count(['3', '11111111']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/fronteira] String composta apenas de dígitos pares: a contagem de ímpares é zero, e o template deve ser preenchido com '0'
    assert odd_count(['02468']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c4_r1():
    # [R1/fronteira] Lista vazia: não há strings de entrada, portanto a saída deve ser uma lista vazia
    assert odd_count([]) == []


def test_c5_r1():
    # [R1/fronteira] String de um único dígito ímpar: contagem igual a 1
    assert odd_count(['7']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c6_r1():
    # [R1/fronteira] String de um único dígito par: contagem igual a 0
    assert odd_count(['4']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c7_r1():
    # [R1/fronteira] Contagem de dois dígitos (todos os dígitos ímpares de uma string longa) é substituída corretamente em todas as ocorrências do template
    assert odd_count(['13579135791357913579']) == ['the number of odd elements 20n the str20ng 20 of the 20nput.']
