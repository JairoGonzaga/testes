"""Testes gerados pela condição B2 (agente v2) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena três números em palavras
    assert sort_numbers('three one five') == 'one three five'


def test_c2_r1():
    # [R1/normal] Entrada com um único número retorna o próprio número
    assert sort_numbers('five') == 'five'


def test_c3_r1():
    # [R1/normal] Ordenação completa de todos os dígitos em ordem inversa
    assert sort_numbers('nine eight seven six five four three two one zero') == 'zero one two three four five six seven eight nine'


def test_c4_r1():
    # [R1/normal] Já ordenada: a saída deve ser igual à entrada
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_c5_r1():
    # [R1/normal] Palavras repetidas devem ser mantidas e agrupadas em ordem
    assert sort_numbers('three one three one') == 'one one three three'


def test_c6_r1():
    # [R1/normal] Ordenação com zero como menor valor
    assert sort_numbers('eight zero five') == 'zero five eight'


def test_c7_r1():
    # [R1/normal] Ordenação com nove como maior valor
    assert sort_numbers('nine two seven') == 'two seven nine'


def test_c8_r1():
    # [R1/normal] Duas palavras iguais retornam as duas na mesma ordem
    assert sort_numbers('four four') == 'four four'


def test_c9_r1():
    # [R1/normal] Par de palavras fora de ordem é trocado
    assert sort_numbers('two one') == 'one two'


def test_c10_r1():
    # [R1/normal] Lista com muitas repetições de vários valores
    assert sort_numbers('seven two seven two seven zero') == 'zero two two seven seven seven'


def test_c11_r1():
    # [R1/normal] Ordenação de palavras de tamanhos diferentes pela ordem numérica e não alfabética
    assert sort_numbers('eight four one') == 'one four eight'


def test_c12_r1():
    # [R1/normal] Sequência alternada de valores baixos e altos
    assert sort_numbers('nine zero eight one seven two') == 'zero one two seven eight nine'


def test_c13_r1():
    # [R1/normal] Cada palavra válida isolada é retornada sem alteração
    assert sort_numbers('six') == 'six'


def test_c14_r1():
    # [R1/fronteira] Menor valor válido 'zero' ao lado do maior 'nine'
    assert sort_numbers('nine zero') == 'zero nine'


def test_c15_r1():
    # [R1/fronteira] Par com valores vizinhos 'eight' e 'nine' ordenados corretamente
    assert sort_numbers('nine eight') == 'eight nine'


def test_c16_r1():
    # [R1/fronteira] Par com valores vizinhos 'zero' e 'one' ordenados corretamente
    assert sort_numbers('one zero') == 'zero one'


def test_c17_r1():
    # [R1/fronteira] Lista com apenas o valor mínimo 'zero' repetido
    assert sort_numbers('zero zero zero') == 'zero zero zero'


def test_c18_r1():
    # [R1/fronteira] Lista com apenas o valor máximo 'nine' repetido
    assert sort_numbers('nine nine nine') == 'nine nine nine'


def test_c19_r1():
    # [R1/invalida] Palavra fora do conjunto válido ('ten') não deve ser aceita
    with pytest.raises(ValueError):
        sort_numbers('three ten one')


def test_c20_r1():
    # [R1/invalida] Entrada com um valor inválido isolado ('eleven')
    with pytest.raises(ValueError):
        sort_numbers('eleven')


def test_c21_r1():
    # [R1/invalida] Dígito numérico em vez de palavra não é válido
    with pytest.raises(ValueError):
        sort_numbers('3 one five')


def test_c22_r1():
    # [R1/invalida] Palavra com letras maiúsculas não pertence ao conjunto válido
    with pytest.raises(ValueError):
        sort_numbers('Three one five')
