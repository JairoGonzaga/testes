"""Testes gerados pela condição B2 (agente v2) para hef015_string_sequence."""

import math

import pytest

from alvo import string_sequence


def test_c1_r1():
    # [R1/fronteira] n=0 deve retornar apenas '0' (limite inferior, sem separador)
    assert string_sequence(0) == '0'


def test_c2_r1():
    # [R1/normal] n=1 deve retornar '0 1' (menor caso com mais de um número)
    assert string_sequence(1) == '0 1'


def test_c3_r1():
    # [R1/normal] n=2 deve incluir os números de 0 até 2 inclusive
    assert string_sequence(2) == '0 1 2'


def test_c4_r1():
    # [R1/normal] n=5 exemplo da docstring
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_c5_r1():
    # [R1/normal] n=3 sequência completa com separadores simples
    assert string_sequence(3) == '0 1 2 3'


def test_c6_r1():
    # [R1/normal] n=4 verifica o último elemento incluído (limite superior inclusivo)
    assert string_sequence(4) == '0 1 2 3 4'


def test_c7_r1():
    # [R1/normal] n=9 último número de um dígito
    assert string_sequence(9) == '0 1 2 3 4 5 6 7 8 9'


def test_c8_r1():
    # [R1/fronteira] n=10 primeiro número com dois dígitos deve aparecer como '10' e não como '1 0'
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_c9_r1():
    # [R1/fronteira] n=11 verifica continuidade após a fronteira de dois dígitos
    assert string_sequence(11) == '0 1 2 3 4 5 6 7 8 9 10 11'


def test_c10_r1():
    # [R1/normal] n=12 número de dois dígitos no meio da sequência
    assert string_sequence(12) == '0 1 2 3 4 5 6 7 8 9 10 11 12'


def test_c14_r1():
    # [R1/normal] n=7 verifica que a saída não tem separador no início
    assert string_sequence(7) == '0 1 2 3 4 5 6 7'


def test_c15_r1():
    # [R1/normal] n=8 verifica que a saída não tem separador no fim
    assert string_sequence(8) == '0 1 2 3 4 5 6 7 8'


def test_c16_r1():
    # [R1/normal] n=15 verifica sequência contínua sem lacunas
    assert string_sequence(15) == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15'


def test_c18_r1():
    # [R1/normal] n=6 valor intermediário simples
    assert string_sequence(6) == '0 1 2 3 4 5 6'


def test_c20_r1():
    # [R1/normal] n=13 verifica número de dois dígitos logo após a fronteira de 12
    assert string_sequence(13) == '0 1 2 3 4 5 6 7 8 9 10 11 12 13'
