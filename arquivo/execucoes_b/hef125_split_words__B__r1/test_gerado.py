"""Testes gerados pela condição B (agente) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto com espaços em branco é dividido em palavras pelo espaço (exemplo da docstring)
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Quando há espaços, a divisão ocorre apenas por espaços, mesmo havendo vírgulas (vírgula não é separador nesse caso)
    assert split_words('Hello, world!') == ['Hello,', 'world!']


def test_c3_r1():
    # [R1/normal] Sem espaços, mas com vírgulas, divide pelas vírgulas (exemplo da docstring)
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_c4_r1():
    # [R1/normal] Várias vírgulas sem espaços geram uma lista com todas as partes
    assert split_words('a,b,c') == ['a', 'b', 'c']


def test_c5_r1():
    # [R1/normal] Sem espaços nem vírgulas, retorna a contagem de letras minúsculas de ordem ímpar no alfabeto (exemplo 'abcdef': a=0, c=2, e=4 são pares; b=1, d=3, f=5 são ímpares -> 3)
    assert split_words('abcdef') == 3


def test_c6_r1():
    # [R1/normal] Contagem de minúsculas de ordem ímpar: 'bdfhj' (b=1, d=3, f=5, h=7, j=9 todos ímpares)
    assert split_words('bdfhj') == 5


def test_c7_r1():
    # [R1/normal] Contagem com letras de ordem par apenas: 'acegi' (a=0, c=2, e=4, g=6, i=8) resulta em zero
    assert split_words('acegi') == 0


def test_c8_r1():
    # [R1/fronteira] Letra 'z' (ord 25, ímpar) deve ser contada como ímpar, valor limite superior do alfabeto
    assert split_words('z') == 1


def test_c9_r1():
    # [R1/fronteira] Letra 'a' (ord 0, par) não deve ser contada, valor limite inferior do alfabeto
    assert split_words('a') == 0


def test_c10_r1():
    # [R1/fronteira] Alfabeto completo: letras minúsculas de ordem ímpar são b,d,f,h,j,l,n,p,r,t,v,x,z = 13
    assert split_words('abcdefghijklmnopqrstuvwxyz') == 13


def test_c11_r1():
    # [R1/fronteira] Texto com um único espaço divide em duas palavras (fronteira da separação por espaço)
    assert split_words('a b') == ['a', 'b']


def test_c12_r1():
    # [R1/fronteira] Texto com uma única vírgula, sem espaços, divide em duas partes
    assert split_words('a,b') == ['a', 'b']


def test_c13_r1():
    # [R1/fronteira] Cadeia vazia não contém espaços nem vírgulas; sem letras minúsculas, a contagem é zero
    assert split_words('') == 0


def test_c14_r1():
    # [R1/normal] Letras maiúsculas não são contadas na regra de contagem de minúsculas de ordem ímpar; 'ABC' não contém minúsculas
    assert split_words('ABC') == 0
