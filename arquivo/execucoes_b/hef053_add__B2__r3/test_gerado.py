"""Testes gerados pela condição B2 (agente v2) para hef053_add."""

import math

import pytest

from alvo import add


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma de 2 e 3 resulta em 5
    assert add(2, 3) == 5


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: soma de 5 e 7 resulta em 12
    assert add(5, 7) == 12


def test_c3_r1():
    # [R1/normal] Soma com zero à direita devolve o próprio x
    assert add(9, 0) == 9


def test_c4_r1():
    # [R1/normal] Soma com zero à esquerda devolve o próprio y
    assert add(0, 9) == 9


def test_c5_r1():
    # [R1/normal] Soma de zeros resulta em zero
    assert add(0, 0) == 0


def test_c6_r1():
    # [R1/normal] Soma de dois inteiros positivos maiores
    assert add(100, 250) == 350


def test_c7_r1():
    # [R1/normal] Soma de dois inteiros negativos
    assert add(-4, -6) == -10


def test_c8_r1():
    # [R1/normal] Soma de número negativo com positivo resultando positivo
    assert add(-3, 10) == 7


def test_c9_r1():
    # [R1/normal] Soma de número negativo com positivo resultando negativo
    assert add(-10, 3) == -7


def test_c10_r1():
    # [R1/normal] Soma de números opostos resulta em zero
    assert add(15, -15) == 0


def test_c11_r1():
    # [R1/normal] Soma com argumentos passados por palavra-chave
    assert add(x=4, y=8) == 12


def test_c12_r1():
    # [R1/normal] Soma com argumentos nomeados em ordem invertida
    assert add(y=8, x=4) == 12


def test_c13_r1():
    # [R1/normal] Soma com um argumento posicional e outro nomeado
    assert add(6, y=1) == 7


def test_c14_r1():
    # [R1/fronteira] Soma de 1 com 1, menor soma positiva possível
    assert add(1, 1) == 2


def test_c15_r1():
    # [R1/fronteira] Soma de -1 com -1, menor soma negativa com inteiros unitários
    assert add(-1, -1) == -2


def test_c16_r1():
    # [R1/fronteira] Soma de -1 com 1 resulta em zero
    assert add(-1, 1) == 0


def test_c17_r1():
    # [R1/fronteira] Soma envolvendo inteiros muito grandes (além de 64 bits)
    assert add(10**30, 10**30) == 2*10**30


def test_c18_r1():
    # [R1/fronteira] Soma de inteiro muito grande negativo com positivo pequeno
    assert add(-10**30, 1) == -10**30+1


def test_c19_r1():
    # [R1/fronteira] Soma de inteiro grande com zero preserva o valor
    assert add(10**18, 0) == 10**18


def test_c20_r1():
    # [R1/normal] Soma com argumentos x e y repetidos por palavra-chave e posição nos mesmos parâmetros, com valores grandes e positivos
    assert add(x=1000, y=2000) == 3000


def test_c21_r1():
    # [R1/invalida] Entrada não numérica em x (string) somada a inteiro deve falhar por operação de tipos incompatíveis
    with pytest.raises(TypeError):
        add('abc', 2)


def test_c22_r1():
    # [R1/invalida] Entrada não numérica em y (string) somada a inteiro deve falhar por operação de tipos incompatíveis
    with pytest.raises(TypeError):
        add(2, 'abc')
