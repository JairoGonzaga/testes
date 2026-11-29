"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodificar string simples 'fghij' (encode de 'abcde')
    r = decode_shift('fghij')
    assert type(r).__name__ == 'str'
    assert r == 'abcde'


def test_c2_r1():
    # [R1/normal] Decodificar palavra curta 'mjqqt' (encode de 'hello')
    r = decode_shift('mjqqt')
    assert type(r).__name__ == 'str'
    assert r == 'hello'


def test_c3_r1():
    # [R1/normal] Decodificar string vazia retorna string vazia
    r = decode_shift('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] Decodificar um único caractere 'f' (encode de 'a')
    r = decode_shift('f')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c5_r1():
    # [R1/normal] Decodificar string com todas as letras do alfabeto codificadas
    r = decode_shift('klmnopqrstuvwxyzabcdefghij')
    assert type(r).__name__ == 'str'
    assert r == 'fghijklmnopqrstuvwxyzabcde'


def test_c7_r1():
    # [R1/fronteira] Letra 'z' codificada como 'e' decodifica para 'z' (maior letra)
    r = decode_shift('e')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c8_r1():
    # [R1/fronteira] Caractere 'a' (início do intervalo cíclico) sem wrap-around na codificação
    r = decode_shift('a')
    assert type(r).__name__ == 'str'
    assert r == 'v'


def test_c9_r1():
    # [R1/fronteira] Caractere 'z' como entrada (fim do intervalo cíclico)
    r = decode_shift('z')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c10_r1():
    # [R1/fronteira] Letras 'u' a 'z' na entrada decodificam com wrap-around para 'p'..'u'
    r = decode_shift('uvwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'pqrstu'


def test_c11_r1():
    # [R1/normal] Decodificar string com letras repetidas
    r = decode_shift('aaaaa')
    assert type(r).__name__ == 'str'
    assert r == 'vvvvv'


def test_c12_r1():
    # [R1/normal] Decodificar palavra 'ijjjj' (encode de 'deeee')
    r = decode_shift('ijjjj')
    assert type(r).__name__ == 'str'
    assert r == 'deeee'


def test_c13_r1():
    # [R1/normal] Decodificar string com todas as letras iguais 'zzz'
    r = decode_shift('zzz')
    assert type(r).__name__ == 'str'
    assert r == 'uuu'


def test_c14_r1():
    # [R1/normal] Decodificar string mista de letras de início e fim do alfabeto 'fz'
    r = decode_shift('fz')
    assert type(r).__name__ == 'str'
    assert r == 'au'


def test_c15_r1():
    # [R1/normal] Decodificar palavra curta 'ymnx' (encode de 'test')
    r = decode_shift('ymnx')
    assert type(r).__name__ == 'str'
    assert r == 'this'


def test_c16_r1():
    # [R1/normal] Decodificar palavra 'fgh' sem wrap-around
    r = decode_shift('fgh')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c17_r1():
    # [R1/normal] Decodificar string com 'a' codificado como 'f' seguido de 'b' como 'g'
    r = decode_shift('fg')
    assert type(r).__name__ == 'str'
    assert r == 'ab'


def test_c18_r1():
    # [R1/normal] Decodificar string longa de letras aleatórias pequena 'mnopq'
    r = decode_shift('mnopq')
    assert type(r).__name__ == 'str'
    assert r == 'hijkl'


def test_c19_r1():
    # [R1/invalida] Entrada com caractere maiúsculo fora do domínio de encode_shift (sem regra definida; apenas verifica que não é aceito como 'a..z' sem comportamento)
    r = decode_shift('F')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c20_r1():
    # [R1/invalida] Entrada com espaço fora do intervalo a..z
    r = decode_shift('f g')
    assert type(r).__name__ == 'str'
    assert r == 'aib'


def test_c21_r1():
    # [R1/invalida] Entrada com dígito fora do intervalo a..z
    r = decode_shift('f1')
    assert type(r).__name__ == 'str'
    assert r == 'az'


def test_c23_r1():
    # [R1/normal] Decodificar string 'kkkkk' (encode de 'fffff')
    r = decode_shift('kkkkk')
    assert type(r).__name__ == 'str'
    assert r == 'fffff'
