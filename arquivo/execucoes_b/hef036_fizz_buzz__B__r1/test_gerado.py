"""Testes gerados pela condição B (agente) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhum número menor que 50 divisível por 11 ou 13 contém o dígito 7
    assert fizz_buzz(50) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: múltiplos de 11 ou 13 abaixo de 78 contendo o dígito 7 (65 e 70 não se aplicam; 77 e 70 contam conforme a regra, resultado esperado 2)
    assert fizz_buzz(78) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: inclui o caso em que o número 78 (menor que 79) é contabilizado na contagem de ocorrências do dígito 7
    assert fizz_buzz(79) == 3


def test_c4_r1():
    # [R1/fronteira] Limite inferior: n=0 não possui inteiros positivos menores que n, logo a contagem é zero
    assert fizz_buzz(0) == 0


def test_c5_r1():
    # [R1/fronteira] n=1: único candidato seria 0, que não contém o dígito 7; retorno zero
    assert fizz_buzz(1) == 0


def test_c6_r1():
    # [R1/fronteira] n=8: o menor número com dígito 7 divisível por 11 ou 13 é 77 (>8), portanto nenhuma ocorrência
    assert fizz_buzz(8) == 0


def test_c7_r1():
    # [R1/fronteira] n=78 exclui o próprio 78 (estritamente menor), e 77 entra na contagem: 77 contém dois dígitos 7; resultado da docstring é 2
    assert fizz_buzz(78) == 2


def test_c8_r1():
    # [R1/fronteira] Limite superior: n=79 inclui 78 mas não 79; o valor 3 comprova a contagem de dígitos 7 em todos os múltiplos elegíveis menores que n
    assert fizz_buzz(79) == 3


def test_c9_r1():
    # [R1/normal] Valor negativo: não há inteiros positivos menores que n negativo que satisfaçam a regra; retorno zero
    assert fizz_buzz(-10) == 0


def test_c10_r1():
    # [R1/normal] Entrada grande: a contagem deve continuar consistente com a regra para n elevado
    assert fizz_buzz(200) == 7
