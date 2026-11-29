"""Testes gerados pela condição B2 (agente v2) para hef039_prime_fib."""

import math

import pytest

from alvo import prime_fib


def test_c1_r1():
    # [R1/normal] Primeiro número de Fibonacci que é primo (n=1) deve ser 2
    assert prime_fib(1) == 2


def test_c2_r1():
    # [R1/normal] Segundo número de Fibonacci primo (n=2) deve ser 3
    assert prime_fib(2) == 3


def test_c3_r1():
    # [R1/normal] Terceiro número de Fibonacci primo (n=3) deve ser 5
    assert prime_fib(3) == 5


def test_c4_r1():
    # [R1/normal] Quarto número de Fibonacci primo (n=4) deve ser 13
    assert prime_fib(4) == 13


def test_c5_r1():
    # [R1/normal] Quinto número de Fibonacci primo (n=5) deve ser 89
    assert prime_fib(5) == 89


def test_c6_r1():
    # [R1/normal] Sexto número de Fibonacci primo (n=6) deve ser 233
    assert prime_fib(6) == 233


def test_c7_r1():
    # [R1/normal] Sétimo número de Fibonacci primo (n=7) deve ser 1597
    assert prime_fib(7) == 1597


def test_c8_r1():
    # [R1/normal] Oitavo número de Fibonacci primo (n=8) deve ser 28657
    assert prime_fib(8) == 28657


def test_c9_r1():
    # [R1/normal] Nono número de Fibonacci primo (n=9) deve ser 514229
    assert prime_fib(9) == 514229


def test_c10_r1():
    # [R1/normal] Décimo número de Fibonacci primo (n=10) deve ser 433494437
    assert prime_fib(10) == 433494437


def test_c11_r1():
    # [R1/fronteira] Limite inferior válido n=1 retorna o primeiro elemento da sequência (2), não 1 (1 é Fibonacci mas não é primo)
    assert prime_fib(1) == 2


def test_c12_r1():
    # [R1/fronteira] Resultado para n=2 deve diferir de n=1, confirmando que o 1 não é contado como primo
    assert prime_fib(2) == 3


def test_c13_r1():
    # [R1/fronteira] Resultado para n=3 deve ser 5 e não 3, confirmando que o 3 é o segundo e não o terceiro termo primo
    assert prime_fib(3) == 5


def test_c14_r1():
    # [R1/normal] Para n=4 o resultado é 13, pulando 8 (Fibonacci não primo) e 21 não é alcançado
    assert prime_fib(4) == 13


def test_c15_r1():
    # [R1/normal] Para n=5 o resultado é 89, pulando 34 (Fibonacci não primo)
    assert prime_fib(5) == 89


def test_c16_r1():
    # [R1/normal] Para n=6 o resultado é 233, pulando 144 (Fibonacci não primo)
    assert prime_fib(6) == 233


def test_c17_r1():
    # [R1/normal] Entrada passada como argumento nomeado deve produzir o mesmo resultado
    assert prime_fib(n=3) == 5


def test_c18_r1():
    # [R1/normal] Chamadas repetidas com a mesma entrada devem produzir o mesmo resultado
    assert prime_fib(4) == 13


def test_c19_r1():
    # [R1/normal] Para n=7 o resultado é 1597, pulando 610 (Fibonacci não primo)
    assert prime_fib(7) == 1597


def test_c20_r1():
    # [R1/normal] Para n=8 o resultado é 28657, pulando 4181 (Fibonacci não primo)
    assert prime_fib(8) == 28657


def test_c21_r1():
    # [R1/invalida] n=0 está fora do domínio de posições válidas (n deve ser ao menos 1); a regra não define retorno para ele
    with pytest.raises(ValueError):
        prime_fib(0)


def test_c22_r1():
    # [R1/invalida] n negativo está fora do domínio de posições válidas
    with pytest.raises(ValueError):
        prime_fib(-1)
