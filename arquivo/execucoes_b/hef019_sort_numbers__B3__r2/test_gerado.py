"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: três números fora de ordem
    r = sort_numbers('three one five')
    assert type(r).__name__ == 'str'
    assert r == 'one three five'


def test_c2_r1():
    # [R1/normal] Ordenação completa de todos os dígitos em ordem crescente, a partir do zero
    r = sort_numbers('zero one two three four five six seven eight nine')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three four five six seven eight nine'


def test_c3_r1():
    # [R1/normal] Ordenação completa de todos os dígitos em ordem decrescente
    r = sort_numbers('nine eight seven six five four three two one zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three four five six seven eight nine'


def test_c4_r1():
    # [R1/normal] Entrada com um único número, sem nada a reordenar
    r = sort_numbers('four')
    assert type(r).__name__ == 'str'
    assert r == 'four'


def test_c5_r1():
    # [R1/normal] Par de números já na ordem correta
    r = sort_numbers('zero nine')
    assert type(r).__name__ == 'str'
    assert r == 'zero nine'


def test_c6_r1():
    # [R1/normal] Par de números fora de ordem
    r = sort_numbers('nine zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero nine'


def test_c7_r1():
    # [R1/normal] Números repetidos devem ser mantidos e agrupados na ordenação
    r = sort_numbers('two one two one')
    assert type(r).__name__ == 'str'
    assert r == 'one one two two'


def test_c8_r1():
    # [R1/normal] Vários números iguais consecutivos
    r = sort_numbers('five five five')
    assert type(r).__name__ == 'str'
    assert r == 'five five five'


def test_c9_r1():
    # [R1/normal] Ordenação de números mistos com repetições
    r = sort_numbers('eight three eight one three')
    assert type(r).__name__ == 'str'
    assert r == 'one three three eight eight'


def test_c10_r1():
    # [R1/normal] Ordenação envolvendo o menor e o maior dígito juntos com outros
    r = sort_numbers('nine five zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero five nine'


def test_c11_r1():
    # [R1/normal] Números com distância de um para o próximo no sentido crescente
    r = sort_numbers('four three two one')
    assert type(r).__name__ == 'str'
    assert r == 'one two three four'


def test_c12_r1():
    # [R1/fronteira] Limite inferior: menor dígito 'zero' isolado na entrada
    r = sort_numbers('zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero'


def test_c13_r1():
    # [R1/fronteira] Limite superior: maior dígito 'nine' isolado na entrada
    r = sort_numbers('nine')
    assert type(r).__name__ == 'str'
    assert r == 'nine'


def test_c16_r1():
    # [R1/fronteira] Entrada vazia: nenhuma palavra a ordenar
    r = sort_numbers('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c17_r1():
    # [R1/fronteira] Dígitos adjacentes no limite inferior da ordem (zero e one)
    r = sort_numbers('one zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero one'


def test_c18_r1():
    # [R1/fronteira] Dígitos adjacentes no limite superior da ordem (eight e nine)
    r = sort_numbers('nine eight')
    assert type(r).__name__ == 'str'
    assert r == 'eight nine'
