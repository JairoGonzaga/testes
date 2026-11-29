"""Testes gerados pela condição B (agente) para hef113_odd_count."""

import math

import pytest

from alvo import odd_count


def test_c1_r1():
    # [R1/normal] Uma única string com 4 dígitos ímpares (1,3,5,7) em '1234567' deve gerar a frase com 4 substituído em todas as posições
    assert odd_count(['1234567']) == ['the number of odd elements 4n the str4ng 4 of the 4nput.']


def test_c2_r1():
    # [R1/normal] Duas strings na lista: a primeira com 1 dígito ímpar e a segunda com 8; cada saída deve refletir sua própria contagem e a ordem deve ser preservada
    assert odd_count(['3', '11111111']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.', 'the number of odd elements 8n the str8ng 8 of the 8nput.']


def test_c3_r1():
    # [R1/fronteira] Lista vazia deve retornar lista vazia, pois há um elemento de saída para cada elemento de entrada
    assert odd_count([]) == []


def test_c4_r1():
    # [R1/fronteira] String com todos os dígitos pares (contagem de ímpares = 0) deve gerar a frase com 0 nas três posições
    assert odd_count(['02468']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c5_r1():
    # [R1/fronteira] String com um único dígito ímpar '7' deve gerar contagem 1 nas três posições
    assert odd_count(['7']) == ['the number of odd elements 1n the str1ng 1 of the 1nput.']


def test_c6_r1():
    # [R1/fronteira] String vazia (sem dígitos, contagem 0) deve gerar a frase com 0 nas três posições
    assert odd_count(['']) == ['the number of odd elements 0n the str0ng 0 of the 0nput.']


def test_c7_r1():
    # [R1/fronteira] Contagem com dois dígitos (todos os 10 dígitos com 5 ímpares) deve substituir o número 5 corretamente nas três posições
    assert odd_count(['1122334455']) == ['the number of odd elements 5n the str5ng 5 of the 5nput.']
