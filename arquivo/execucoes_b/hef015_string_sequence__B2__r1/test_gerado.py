"""Testes gerados pela condição B2 (agente v2) para hef015_string_sequence."""

import math

import pytest

from alvo import string_sequence


def test_c1_r1():
    # [R1/fronteira] n=0 deve retornar apenas '0' (limite inferior, único elemento)
    assert string_sequence(0) == '0'


def test_c2_r1():
    # [R1/normal] n=5 exemplo da docstring: números de 0 a 5 separados por espaço
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_c3_r1():
    # [R1/normal] n=1 gera '0 1' (menor caso com dois elementos)
    assert string_sequence(1) == '0 1'


def test_c4_r1():
    # [R1/normal] n=2 gera '0 1 2'
    assert string_sequence(2) == '0 1 2'


def test_c5_r1():
    # [R1/normal] n=3 gera '0 1 2 3'
    assert string_sequence(3) == '0 1 2 3'


def test_c6_r1():
    # [R1/normal] n=4 gera '0 1 2 3 4'
    assert string_sequence(4) == '0 1 2 3 4'


def test_c7_r1():
    # [R1/normal] n=9 gera sequência de 0 a 9 (fronteira de um dígito)
    assert string_sequence(9) == '0 1 2 3 4 5 6 7 8 9'


def test_c8_r1():
    # [R1/fronteira] n=10 deve incluir o número de dois dígitos '10' como último elemento
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_c9_r1():
    # [R1/fronteira] n=11 inclui 10 e 11 corretamente após a transição de um para dois dígitos
    assert string_sequence(11) == '0 1 2 3 4 5 6 7 8 9 10 11'


def test_c10_r1():
    # [R1/normal] n=12 gera sequência inclusiva até 12
    assert string_sequence(12) == '0 1 2 3 4 5 6 7 8 9 10 11 12'


def test_c11_r1():
    # [R1/normal] n=20 verifica sequência com dezenas e separador espaço entre todos os elementos
    assert string_sequence(20) == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20'


def test_c14_r1():
    # [R1/normal] n=7 gera '0 1 2 3 4 5 6 7' (valor intermediário pequeno)
    assert string_sequence(7) == '0 1 2 3 4 5 6 7'


def test_c15_r1():
    # [R1/normal] n=15 verifica inclusão do limite superior 15 com separadores
    assert string_sequence(15) == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15'


def test_c18_r1():
    # [R1/normal] n=3 com argumento passado como keyword deve produzir mesmo resultado
    assert string_sequence(n=3) == '0 1 2 3'


def test_c19_r1():
    # [R1/normal] n=8 verifica que o resultado contém o número de elementos esperado
    assert string_sequence(8) == '0 1 2 3 4 5 6 7 8'


def test_c20_r1():
    # [R1/normal] n=6 gera '0 1 2 3 4 5 6' com separadores de espaço simples
    assert string_sequence(6) == '0 1 2 3 4 5 6'


def test_c21_r1():
    # [R1/normal] n=30 verifica sequência com dois dígitos e separador espaço
    assert string_sequence(30) == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30'
