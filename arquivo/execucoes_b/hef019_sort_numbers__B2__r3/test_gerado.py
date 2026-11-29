"""Testes gerados pela condição B2 (agente v2) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena três números por valor crescente
    assert sort_numbers('three one five') == 'one three five'


def test_c2_r1():
    # [R1/normal] Ordena todos os dígitos de zero a nove, partindo da ordem inversa
    assert sort_numbers('nine eight seven six five four three two one zero') == 'zero one two three four five six seven eight nine'


def test_c3_r1():
    # [R1/normal] Entrada já ordenada deve permanecer inalterada
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_c4_r1():
    # [R1/normal] Palavra única retorna a própria palavra
    assert sort_numbers('seven') == 'seven'


def test_c5_r1():
    # [R1/normal] Duas palavras fora de ordem são ordenadas
    assert sort_numbers('nine zero') == 'zero nine'


def test_c6_r1():
    # [R1/normal] Números repetidos são mantidos e ordenados juntos
    assert sort_numbers('five one five one') == 'one one five five'


def test_c7_r1():
    # [R1/normal] Palavra repetida em todas as posições
    assert sort_numbers('four four four') == 'four four four'


def test_c8_r1():
    # [R1/normal] Ordenação por valor numérico, não alfabética ('eight' vem antes de 'five' e 'zero' antes de 'one')
    assert sort_numbers('eight zero five') == 'zero five eight'


def test_c9_r1():
    # [R1/normal] Ordenação alfabética enganaria: 'nine' e 'one' com 'eight' e 'seven' misturados
    assert sort_numbers('nine seven one eight') == 'one seven eight nine'


def test_c10_r1():
    # [R1/normal] Vários elementos iguais com um diferente no meio
    assert sort_numbers('two two one two') == 'one two two two'


def test_c11_r1():
    # [R1/normal] Par zero e nove no início e fim de uma sequência desordenada
    assert sort_numbers('nine four six zero') == 'zero four six nine'


def test_c12_r1():
    # [R1/normal] Sequência com todos os dez valores válidos em ordem embaralhada e repetidos
    assert sort_numbers('six three nine zero one eight two seven four five zero nine') == 'zero zero one two three four five six seven eight nine nine'


def test_c13_r1():
    # [R1/fronteira] Limite inferior: 'zero' é o menor valor e deve vir primeiro
    assert sort_numbers('one zero') == 'zero one'


def test_c14_r1():
    # [R1/fronteira] Limite superior: 'nine' é o maior valor e deve vir por último
    assert sort_numbers('nine eight') == 'eight nine'


def test_c15_r1():
    # [R1/fronteira] Extremos zero e nove isolados, ambos na ordem invertida
    assert sort_numbers('nine zero') == 'zero nine'


def test_c16_r1():
    # [R1/fronteira] Par de valores vizinhos no limite (eight e nine) já em ordem
    assert sort_numbers('eight nine') == 'eight nine'


def test_c17_r1():
    # [R1/fronteira] Entrada vazia: nenhuma palavra a ordenar, retorno vazio
    assert sort_numbers('') == ''


def test_c18_r1():
    # [R1/invalida] Palavra fora do conjunto válido ('ten') deve gerar erro
    with pytest.raises(ValueError):
        sort_numbers('three ten one')


def test_c19_r1():
    # [R1/invalida] Dígito escrito em numeral ('3') não é palavra válida
    with pytest.raises(ValueError):
        sort_numbers('3 one')


def test_c20_r1():
    # [R1/invalida] Palavra com letra maiúscula não pertence ao conjunto válido
    with pytest.raises(ValueError):
        sort_numbers('Three one')
