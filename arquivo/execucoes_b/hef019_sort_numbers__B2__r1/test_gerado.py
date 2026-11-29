"""Testes gerados pela condição B2 (agente v2) para hef019_sort_numbers."""

import math

import pytest

from alvo import sort_numbers


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: três números desordenados são ordenados do menor para o maior
    assert sort_numbers('three one five') == 'one three five'


def test_c2_r1():
    # [R1/normal] Lista já ordenada permanece igual
    assert sort_numbers('zero one two') == 'zero one two'


def test_c3_r1():
    # [R1/normal] Lista em ordem decrescente é invertida para ordem crescente
    assert sort_numbers('nine eight seven six five four three two one zero') == 'zero one two three four five six seven eight nine'


def test_c4_r1():
    # [R1/normal] Entrada com um único número é devolvida sem alteração
    assert sort_numbers('five') == 'five'


def test_c5_r1():
    # [R1/normal] Entrada com apenas dois números desordenados é ordenada
    assert sort_numbers('nine zero') == 'zero nine'


def test_c6_r1():
    # [R1/normal] Todos os dez números válidos em ordem aleatória são ordenados
    assert sort_numbers('four eight zero two nine one seven three six five') == 'zero one two three four five six seven eight nine'


def test_c7_r1():
    # [R1/normal] Números repetidos são mantidos e agrupados na ordem crescente
    assert sort_numbers('two five two one five') == 'one two two five five'


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais permanecem iguais
    assert sort_numbers('three three three') == 'three three three'


def test_c9_r1():
    # [R1/normal] Zero é tratado como menor valor possível
    assert sort_numbers('one zero') == 'zero one'


def test_c10_r1():
    # [R1/normal] Nove é tratado como maior valor possível
    assert sort_numbers('nine one') == 'one nine'


def test_c11_r1():
    # [R1/normal] Ordenação ocorre pelo valor numérico e não pela ordem alfabética das palavras
    assert sort_numbers('eight four one') == 'one four eight'


def test_c12_r1():
    # [R1/normal] Palavras 'six' e 'seven' ordenadas corretamente frente a 'two' e 'three' (ordem alfabética difere)
    assert sort_numbers('seven two six three') == 'two three six seven'


def test_c13_r1():
    # [R1/fronteira] Par 'zero' e 'nine' nos extremos do intervalo válido em ordem invertida
    assert sort_numbers('nine zero') == 'zero nine'


def test_c14_r1():
    # [R1/fronteira] Vizinhos próximos no limite inferior (zero e one) em ordem invertida
    assert sort_numbers('one zero one zero') == 'zero zero one one'


def test_c15_r1():
    # [R1/fronteira] Vizinhos próximos no limite superior (eight e nine) em ordem invertida
    assert sort_numbers('nine eight') == 'eight nine'


def test_c16_r1():
    # [R1/normal] Lista com muitos elementos repetidos e misturados é ordenada corretamente
    assert sort_numbers('nine one nine one zero zero nine') == 'zero zero one one nine nine nine'


def test_c17_r1():
    # [R1/invalida] Entrada vazia: nenhuma palavra válida a ordenar, o retorno esperado é string vazia
    assert sort_numbers('') == ''


def test_c18_r1():
    # [R1/invalida] Palavra fora do conjunto válido ('ten') deve gerar erro
    with pytest.raises(ValueError):
        sort_numbers('three ten one')


def test_c19_r1():
    # [R1/invalida] Dígito numérico em vez de palavra não é valor válido
    with pytest.raises(ValueError):
        sort_numbers('3 one five')


def test_c20_r1():
    # [R1/invalida] Palavra em maiúsculas não pertence ao conjunto válido informado
    with pytest.raises(ValueError):
        sort_numbers('Three one five')


def test_c21_r1():
    # [R1/invalida] Palavra inválida isolada (não numeral) deve gerar erro
    with pytest.raises(ValueError):
        sort_numbers('hello')
