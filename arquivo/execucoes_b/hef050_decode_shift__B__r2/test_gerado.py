"""Testes gerados pela condição B (agente) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodifica uma string codificada por encode_shift com letras minúsculas simples (fwkl -> abcd deslocado de 5)
    assert decode_shift('fwkl') == 'abcd'


def test_c2_r1():
    # [R1/normal] Decodifica a palavra 'hello' codificada, verificando o retorno da operação inversa
    assert decode_shift('mjqqt') == 'hello'


def test_c3_r1():
    # [R1/fronteira] Decodifica a letra 'a' codificada, que é o início do alfabeto, exigindo a volta circular (f -> a)
    assert decode_shift('f') == 'a'


def test_c4_r1():
    # [R1/fronteira] Decodifica a letra 'z' codificada, verificando o limite superior do alfabeto (e -> z)
    assert decode_shift('e') == 'z'


def test_c5_r1():
    # [R1/fronteira] Decodifica a string vazia, que deve retornar string vazia
    assert decode_shift('') == ''


def test_c6_r1():
    # [R1/normal] Decodifica uma string que, codificada, contém todas as letras do alfabeto, verificando a inversão completa
    assert decode_shift('fghijklmnopqrstuvwxyzabcde') == 'abcdefghijklmnopqrstuvwxyz'


def test_c7_r1():
    # [R1/normal] Verifica a propriedade de ida e volta: decodificar a versão codificada de 'thequickbrownfox' retorna a string original
    assert decode_shift('ymjvzsijgwtrsktaj') == 'thequickbrownfox'
