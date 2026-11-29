"""Testes gerados pela condição B2 (agente v2) para hef039_prime_fib."""

import math

import pytest

from alvo import prime_fib


def test_c1_r1():
    # [R1/normal] Primeiro número que é Fibonacci e primo é 2
    assert prime_fib(1) == 2


def test_c2_r1():
    # [R1/normal] Segundo número que é Fibonacci e primo é 3
    assert prime_fib(2) == 3


def test_c3_r1():
    # [R1/normal] Terceiro número que é Fibonacci e primo é 5
    assert prime_fib(3) == 5


def test_c4_r1():
    # [R1/normal] Quarto número que é Fibonacci e primo é 13
    assert prime_fib(4) == 13


def test_c5_r1():
    # [R1/normal] Quinto número que é Fibonacci e primo é 89
    assert prime_fib(5) == 89


def test_c6_r1():
    # [R1/normal] Sexto termo da sequência de Fibonacci-primos é 233
    assert prime_fib(6) == 233


def test_c7_r1():
    # [R1/normal] Sétimo termo da sequência de Fibonacci-primos é 1597
    assert prime_fib(7) == 1597


def test_c8_r1():
    # [R1/normal] Oitavo termo da sequência de Fibonacci-primos é 28657
    assert prime_fib(8) == 28657


def test_c9_r1():
    # [R1/normal] Nono termo da sequência de Fibonacci-primos é 514229
    assert prime_fib(9) == 514229


def test_c10_r1():
    # [R1/normal] Décimo termo da sequência de Fibonacci-primos é 433494437
    assert prime_fib(10) == 433494437


def test_c11_r1():
    # [R1/normal] Chamada com argumento nomeado n=1 retorna 2
    assert prime_fib(n=1) == 2


def test_c12_r1():
    # [R1/normal] Chamada com argumento nomeado n=5 retorna 89
    assert prime_fib(n=5) == 89


def test_c13_r1():
    # [R1/normal] Resultado para n=3 é o inteiro 5 (valor exato)
    assert prime_fib(3) == 5


def test_c14_r1():
    # [R1/normal] Resultado para n=4 é o inteiro 13 (valor exato)
    assert prime_fib(4) == 13


def test_c15_r1():
    # [R1/normal] Sequência é crescente: termo 3 maior que termo 2
    assert prime_fib(3) == 5


def test_c16_r1():
    # [R1/fronteira] Limite inferior n=1 retorna o primeiro termo, 2
    assert prime_fib(1) == 2


def test_c17_r1():
    # [R1/fronteira] Logo acima do limite inferior: n=2 retorna 3, diferente do primeiro termo
    assert prime_fib(2) == 3


def test_c18_r1():
    # [R1/invalida] n=0 está fora do domínio (n deve ser ≥ 1)
    with pytest.raises(ValueError):
        prime_fib(0)


def test_c19_r1():
    # [R1/invalida] n negativo está fora do domínio
    with pytest.raises(ValueError):
        prime_fib(-1)


def test_c20_r1():
    # [R1/invalida] n negativo maior em módulo está fora do domínio
    with pytest.raises(ValueError):
        prime_fib(-5)
