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
    # [R1/normal] Sequência já ordenada permanece inalterada
    r = sort_numbers('zero one two three')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three'


def test_c3_r1():
    # [R1/normal] Sequência em ordem decrescente é invertida para ordem crescente
    r = sort_numbers('nine eight seven')
    assert type(r).__name__ == 'str'
    assert r == 'seven eight nine'


def test_c4_r1():
    # [R1/normal] Conjunto completo de dígitos embaralhado é ordenado de zero a nove
    r = sort_numbers('nine four six zero eight one three two seven five')
    assert type(r).__name__ == 'str'
    assert r == 'zero one two three four five six seven eight nine'


def test_c5_r1():
    # [R1/normal] Palavras repetidas são preservadas e agrupadas na ordem crescente
    r = sort_numbers('two zero two one zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero zero one two two'


def test_c6_r1():
    # [R1/normal] Par de palavras fora de ordem é trocado
    r = sort_numbers('five two')
    assert type(r).__name__ == 'str'
    assert r == 'two five'


def test_c7_r1():
    # [R1/normal] Palavra única retorna ela mesma
    r = sort_numbers('four')
    assert type(r).__name__ == 'str'
    assert r == 'four'


def test_c8_r1():
    # [R1/normal] Todos os elementos iguais permanecem iguais
    r = sort_numbers('six six six')
    assert type(r).__name__ == 'str'
    assert r == 'six six six'


def test_c9_r1():
    # [R1/normal] Zero como menor valor é posicionado primeiro
    r = sort_numbers('one zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero one'


def test_c10_r1():
    # [R1/normal] Nove como maior valor é posicionado por último
    r = sort_numbers('nine one')
    assert type(r).__name__ == 'str'
    assert r == 'one nine'


def test_c11_r1():
    # [R1/normal] Mistura de repetições e valores extremos ordenada corretamente
    r = sort_numbers('nine zero nine zero five')
    assert type(r).__name__ == 'str'
    assert r == 'zero zero five nine nine'


def test_c12_r1():
    # [R1/normal] Ordenação de três palavras com elementos repetidos no início e fim
    r = sort_numbers('eight three eight')
    assert type(r).__name__ == 'str'
    assert r == 'three eight eight'


def test_c13_r1():
    # [R1/fronteira] Menor entrada não vazia possível: uma única palavra 'zero'
    r = sort_numbers('zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero'


def test_c14_r1():
    # [R1/fronteira] Maior valor isolado 'nine' como única palavra
    r = sort_numbers('nine')
    assert type(r).__name__ == 'str'
    assert r == 'nine'


def test_c15_r1():
    # [R1/fronteira] Limite inferior 'zero' seguido do limite superior 'nine' em ordem invertida
    r = sort_numbers('nine zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero nine'


def test_c16_r1():
    # [R1/fronteira] Valores adjacentes nos extremos 'eight' e 'nine' em ordem invertida
    r = sort_numbers('nine eight')
    assert type(r).__name__ == 'str'
    assert r == 'eight nine'


def test_c18_r1():
    # [R1/fronteira] Duas ocorrências do mesmo extremo 'zero' sem outros elementos
    r = sort_numbers('zero zero')
    assert type(r).__name__ == 'str'
    assert r == 'zero zero'


def test_c19_r1():
    # [R1/fronteira] Duas ocorrências do mesmo extremo 'nine' sem outros elementos
    r = sort_numbers('nine nine')
    assert type(r).__name__ == 'str'
    assert r == 'nine nine'


def test_c20_r1():
    # [R1/invalida] String vazia, sem palavras válidas, fora do domínio descrito pela regra
    r = sort_numbers('')
    assert type(r).__name__ == 'str'
    assert r == ''
