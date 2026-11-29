"""Testes gerados pela condição B (agente) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhum múltiplo de 11 ou 13 abaixo de 50 contém o dígito 7
    assert fizz_buzz(50) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: múltiplos de 11 ou 13 abaixo de 78 que contêm o dígito 7 são 77 e 70 (2 ocorrências)
    assert fizz_buzz(78) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: com n=79, o número 79 não é múltiplo de 11 nem de 13, portanto a contagem permanece 3 (77 e 70 e 77 conta o 7 duas vezes -> 3 ocorrências no total)
    assert fizz_buzz(79) == 3


def test_c4_r1():
    # [R1/fronteira] Limite inferior: n=0 não possui inteiros positivos menores que ele, resultado 0
    assert fizz_buzz(0) == 0


def test_c5_r1():
    # [R1/fronteira] Limite: n=1, apenas o inteiro 0 é menor que 1, e 0 é divisível por 11 mas não contém o dígito 7, resultado 0
    assert fizz_buzz(1) == 0


def test_c6_r1():
    # [R1/fronteira] Fronteira exata do dígito 7: n=8 inclui o 7 apenas se for múltiplo de 11 ou 13; 7 não é, logo resultado 0
    assert fizz_buzz(8) == 0


def test_c7_r1():
    # [R1/fronteira] n=12 inclui o 11 (divisível por 11, sem dígito 7) e o 0; nenhum dígito 7, resultado 0
    assert fizz_buzz(12) == 0


def test_c8_r1():
    # [R1/fronteira] n=71 inclui o 70 (divisível por 7? não; por 11 ou 13? 70 não é) — verifica que 70 não entra; único candidato válido com dígito 7 abaixo de 71 é 65? não contém 7; resultado 0
    assert fizz_buzz(71) == 0


def test_c9_r1():
    # [R1/fronteira] n=78 inclui 77 (divisível por 11, dois dígitos 7 -> 2 ocorrências) e 70 não entra porque 70 não é divisível por 11 nem 13; resultado 2 já coberto por C2, aqui reforça o limite exclusivo n: 78 não é in
    assert fizz_buzz(78) == 2


def test_c10_r1():
    # [R1/normal] Entrada negativa: nenhum inteiro não negativo é menor que n negativo que satisfaça a condição; resultado 0
    assert fizz_buzz(-5) == 0


def test_c11_r1():
    # [R1/normal] Múltiplo de 13 contendo 7: 13*7=91 não contém 7; 13*... o número 17 não é múltiplo de 13 — para n=100 a contagem deve incluir 77 e 70 e 97 (não múltiplo de 11/13), verificando a regra com 13 também vi
    assert fizz_buzz(100) == 4
