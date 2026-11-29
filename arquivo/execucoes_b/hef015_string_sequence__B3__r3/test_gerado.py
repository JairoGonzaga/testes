"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef015_string_sequence."""

import math

import pytest

from alvo import string_sequence


def test_c1_r1():
    # [R1/fronteira] Menor valor de n: zero deve produzir apenas '0'
    r = string_sequence(0)
    assert type(r).__name__ == 'str'
    assert r == '0'


def test_c2_r1():
    # [R1/normal] n=1 gera a sequência '0 1' com um único delimitador
    r = string_sequence(1)
    assert type(r).__name__ == 'str'
    assert r == '0 1'


def test_c3_r1():
    # [R1/normal] n=2 gera '0 1 2', verificando a sequência crescente
    r = string_sequence(2)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring com n=5
    r = string_sequence(5)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5'


def test_c5_r1():
    # [R1/normal] n=3, valor pequeno intermediário
    r = string_sequence(3)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3'


def test_c6_r1():
    # [R1/normal] n=4, verifica o último número inclusivo
    r = string_sequence(4)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4'


def test_c7_r1():
    # [R1/normal] n=6, sequência um pouco mais longa
    r = string_sequence(6)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6'


def test_c8_r1():
    # [R1/normal] n=7, confirma inclusão do limite superior
    r = string_sequence(7)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7'


def test_c9_r1():
    # [R1/normal] n=9, mesmo intervalo de dígitos de um byte decimal
    r = string_sequence(9)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9'


def test_c10_r1():
    # [R1/fronteira] n=10, primeiro valor com dois dígitos, sem separador interno
    r = string_sequence(10)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10'


def test_c11_r1():
    # [R1/fronteira] n=11, logo após a transição para dois dígitos
    r = string_sequence(11)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11'


def test_c12_r1():
    # [R1/normal] n=12, verifica que 10, 11, 12 aparecem como tokens inteiros
    r = string_sequence(12)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12'


def test_c13_r1():
    # [R1/normal] n=15, sequência com vários números de dois dígitos
    r = string_sequence(15)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15'


def test_c14_r1():
    # [R1/normal] n=20, faixa de dezenas completa
    r = string_sequence(20)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20'


def test_c15_r1():
    # [R1/normal] n=25, sequência média com números de dois dígitos
    r = string_sequence(25)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25'


def test_c16_r1():
    # [R1/normal] n=99, limite superior de dois dígitos
    r = string_sequence(99)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99'


def test_c17_r1():
    # [R1/fronteira] n=100, transição para três dígitos
    r = string_sequence(100)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100'


def test_c18_r1():
    # [R1/normal] n=101, logo após a transição para três dígitos
    r = string_sequence(101)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101'


def test_c19_r1():
    # [R1/normal] n=50, valor redondo intermediário
    r = string_sequence(50)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50'


def test_c20_r1():
    # [R1/normal] n=8, valor de dígito único próximo ao limite
    r = string_sequence(8)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8'


def test_c21_r1():
    # [R1/normal] n=30, sequência longa com tokens de dois dígitos
    r = string_sequence(30)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30'


def test_c22_r1():
    # [R1/normal] n=13, outro valor de dois dígitos intermediário
    r = string_sequence(13)
    assert type(r).__name__ == 'str'
    assert r == '0 1 2 3 4 5 6 7 8 9 10 11 12 13'
