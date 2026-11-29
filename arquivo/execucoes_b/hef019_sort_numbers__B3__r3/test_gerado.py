"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: três números fora de ordem são ordenados do menor para o maior
    r = sort_numbers('three one five')
    assert type(r).__name__ == 'str'
    assert r == 'one three five'


def test_c2_r1():
    # [R1/normal] Ordenação de todos os dígitos por extenso em ordem invertida
    r = sort_numbers('nine eight seven six five four three two one zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three four five six seven eight nine'


def test_c3_r1():
    # [R1/normal] Já está ordenada: a saída deve permanecer igual
    r = sort_numbers('zero one two three')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three'


def test_c4_r1():
    # [R1/normal] Um único número: retorna a própria palavra
    r = sort_numbers('five')
    assert type(r).__name__ == 'str'
    assert r == 'five'


def test_c5_r1():
    # [R1/normal] Dois números em ordem invertida
    r = sort_numbers('two one')
    assert type(r).__name__ == 'str'
    assert r == 'one two'


def test_c6_r1():
    # [R1/normal] Palavras repetidas devem ser mantidas e agrupadas na ordenação
    r = sort_numbers('four two four one two')
    assert type(r).__name__ == 'str'
    assert r == 'one two two four four'


def test_c7_r1():
    # [R1/normal] Valor zero no início de uma sequência desordenada deve continuar sendo o menor
    r = sort_numbers('nine zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero nine'


def test_c8_r1():
    # [R1/normal] Valor nove no início de uma sequência desordenada deve ir para o fim
    r = sort_numbers('nine one eight')
    assert type(r).__name__ == 'str'
    assert r == 'one eight nine'


def test_c9_r1():
    # [R1/normal] Mesmo número repetido várias vezes deve permanecer igual
    r = sort_numbers('six six six')
    assert type(r).__name__ == 'str'
    assert r == 'six six six'


def test_c10_r1():
    # [R1/normal] Ordenação com quatro palavras variadas
    r = sort_numbers('seven three eight one')
    assert type(r).__name__ == 'str'
    assert r == 'one three seven eight'


def test_c11_r1():
    # [R1/fronteira] Limite inferior: string contendo apenas 'zero'
    r = sort_numbers('zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero'


def test_c12_r1():
    # [R1/fronteira] Limite superior: string contendo apenas 'nine'
    r = sort_numbers('nine')
    assert type(r).__name__ == 'str'
    assert r == 'nine'


def test_c14_r1():
    # [R1/fronteira] Par de palavras vizinhas no domínio ('eight' e 'nine') em ordem invertida
    r = sort_numbers('nine eight')
    assert type(r).__name__ == 'str'
    assert r == 'eight nine'


def test_c15_r1():
    # [R1/fronteira] Entrada vazia: não há números a ordenar, retorna string vazia
    r = sort_numbers('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c16_r1():
    # [R1/fronteira] Espaços duplos entre palavras, delimitação por espaço deve ser respeitada
    r = sort_numbers('three  one')
    assert type(r).__name__ == 'str'
    assert r == 'one three'


def test_c20_r1():
    # [R1/invalida] Entrada contendo apenas espaços: nenhuma palavra válida presente
    r = sort_numbers('   ')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c21_r1():
    # [R1/normal] Sequência longa e mista para verificar ordenação completa
    r = sort_numbers('eight four zero nine two seven one six three five')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three four five six seven eight nine'


def test_c22_r1():
    # [R1/normal] Duas palavras iguais e uma diferente, ordem de entrada variada
    r = sort_numbers('five zero five')
    assert type(r).__name__ == 'str'
    assert r == 'zero five five'
