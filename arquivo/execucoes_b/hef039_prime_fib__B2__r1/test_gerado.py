"""Testes gerados pela condição B2 (agente v2) para hef039_prime_fib."""

import math

import pytest

from alvo import prime_fib


def test_c1_r1():
    # [R1/normal] Primeiro número de Fibonacci que é primo é 2 (primeiro termo primo da sequência)
    assert prime_fib(1) == 2


def test_c2_r1():
    # [R1/normal] Segundo número primo de Fibonacci é 3
    assert prime_fib(2) == 3


def test_c3_r1():
    # [R1/normal] Terceiro número primo de Fibonacci é 5
    assert prime_fib(3) == 5


def test_c4_r1():
    # [R1/normal] Quarto número primo de Fibonacci é 13
    assert prime_fib(4) == 13


def test_c5_r1():
    # [R1/normal] Quinto número primo de Fibonacci é 89
    assert prime_fib(5) == 89


def test_c6_r1():
    # [R1/normal] Sexto número primo de Fibonacci é 233 (próximo termo primo da sequência de Fibonacci após 89)
    assert prime_fib(6) == 233


def test_c7_r1():
    # [R1/normal] Sétimo número primo de Fibonacci é 1597
    assert prime_fib(7) == 1597


def test_c8_r1():
    # [R1/normal] Oitavo número primo de Fibonacci é 28657
    assert prime_fib(8) == 28657


def test_c9_r1():
    # [R1/normal] Nono número primo de Fibonacci é 514229
    assert prime_fib(9) == 514229


def test_c10_r1():
    # [R1/normal] Décimo número primo de Fibonacci é 433494437
    assert prime_fib(10) == 433494437


def test_c11_r1():
    # [R1/normal] Verifica que o resultado para n=1 é o primeiro primo de Fibonacci, sendo 2 e não 1 (1 é Fibonacci mas não é primo)
    assert prime_fib(1) == 2


def test_c12_r1():
    # [R1/normal] Verifica que o resultado para n=2 não é 2 novamente, mas o segundo termo distinto 3
    assert prime_fib(2) == 3


def test_c13_r1():
    # [R1/normal] Verifica que o resultado para n=4 é 13 e não 8 (8 é Fibonacci mas não é primo)
    assert prime_fib(4) == 13


def test_c14_r1():
    # [R1/normal] Verifica que o resultado para n=5 é 89 e não 55 (55 é Fibonacci mas não é primo)
    assert prime_fib(5) == 89


def test_c15_r1():
    # [R1/normal] Chamada com argumento nomeado n=3
    assert prime_fib(n=3) == 5


def test_c16_r1():
    # [R1/fronteira] Fronteira inferior: n=1 é o menor valor de entrada válido e retorna o primeiro primo de Fibonacci
    assert prime_fib(1) == 2


def test_c17_r1():
    # [R1/fronteira] Transição entre o 4º e o 5º resultado: após 13 vem 89
    assert prime_fib(5) == 89


def test_c18_r1():
    # [R1/fronteira] Transição entre o 2º e o 3º resultado: após 3 vem 5
    assert prime_fib(3) == 5


def test_c19_r1():
    # [R1/fronteira] Entrada zero: n=0 não corresponde a nenhum termo da sequência 1-indexada descrita pelos exemplos
    with pytest.raises(ValueError):
        prime_fib(0)


def test_c20_r1():
    # [R1/invalida] Entrada negativa: n=-1 não corresponde a nenhum termo da sequência descrita
    with pytest.raises(ValueError):
        prime_fib(-1)


def test_c21_r1():
    # [R1/invalida] Entrada não inteira: n do tipo float não é um índice válido
    with pytest.raises(TypeError):
        prime_fib(1.5)


def test_c22_r1():
    # [R1/invalida] Entrada do tipo string não é um inteiro válido
    with pytest.raises(TypeError):
        prime_fib('3')
