import pytest
from typing import List

from alvo import concatenate


# R1 — Concatena uma lista de strings em uma única string.

def test_r1_lista_vazia_retorna_string_vazia():
    # R1: concatenate([]) == ''
    assert concatenate([]) == ''


def test_r1_concatena_tres_strings_na_ordem():
    # R1: concatenate(['a', 'b', 'c']) == 'abc'
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento_retorna_o_proprio_elemento():
    # R1 (valor-limite): lista unitária concatenada resulta no próprio elemento
    assert concatenate(['xyz']) == 'xyz'


def test_r1_preserva_ordem_dos_elementos():
    # R1: a ordem da lista de entrada define a ordem na saída
    assert concatenate(['c', 'a', 'b']) == 'cab'


def test_r1_strings_vazias_na_lista_nao_alteram_resultado():
    # R1 (valor-limite): elementos vazios contribuem com nada para a concatenação
    assert concatenate(['', 'a', '', 'b', '']) == 'ab'


def test_r1_apenas_strings_vazias_resulta_em_string_vazia():
    # R1 (valor-limite): lista só com strings vazias produz ''
    assert concatenate(['', '', '']) == ''


def test_r1_retorna_tipo_str():
    # R1: o resultado é uma única string
    resultado = concatenate(['a', 'b'])
    assert isinstance(resultado, str)


def test_r1_concatena_strings_multicaracteres():
    # R1: elementos com múltiplos caracteres são concatenados integralmente
    assert concatenate(['foo', 'bar', 'baz']) == 'foobarbaz'
