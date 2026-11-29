"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef050_decode_shift."""

import math

import pytest

from alvo import decode_shift


def test_c1_r1():
    # [R1/normal] Decodificação de uma palavra simples cifrada com encode_shift (hello -> mjqqt)
    r = decode_shift('mjqqt')
    assert type(r).__name__ == 'str'
    assert r == 'hello'


def test_c2_r1():
    # [R1/normal] Decodificação de uma única letra no meio do alfabeto
    r = decode_shift('f')
    assert type(r).__name__ == 'str'
    assert r == 'a'


def test_c3_r1():
    # [R1/normal] Decodificação de palavra curta com letras variadas
    r = decode_shift('ymnx')
    assert type(r).__name__ == 'str'
    assert r == 'this'


def test_c4_r1():
    # [R1/normal] Decodificação de string com todas as letras do alfabeto cifradas
    r = decode_shift('fghijklmnopqrstuvwxyzabcde')
    assert type(r).__name__ == 'str'
    assert r == 'abcdefghijklmnopqrstuvwxyz'


def test_c5_r1():
    # [R1/normal] Decodificação de string cuja versão cifrada contém letras que deram a volta no alfabeto (vwxyz -> abcde)
    r = decode_shift('vwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'qrstu'


def test_c7_r1():
    # [R1/fronteira] Limite superior do alfabeto: 'z' cifrado vira 'e' e deve decodificar de volta para 'z'
    r = decode_shift('e')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c8_r1():
    # [R1/fronteira] Limite do wrap-around: 'v' cifrado vira 'a'
    r = decode_shift('a')
    assert type(r).__name__ == 'str'
    assert r == 'v'


def test_c9_r1():
    # [R1/fronteira] Limite do wrap-around: 'u' cifrado vira 'z'
    r = decode_shift('z')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c11_r1():
    # [R1/fronteira] Entrada vazia deve retornar string vazia
    r = decode_shift('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c13_r1():
    # [R1/normal] Palavra com repetição de letras, verificando o deslocamento uniforme
    r = decode_shift('aaaa')
    assert type(r).__name__ == 'str'
    assert r == 'vvvv'


def test_c14_r1():
    # [R1/normal] Sequência de letras consecutivas no alfabeto cifradas
    r = decode_shift('fghij')
    assert type(r).__name__ == 'str'
    assert r == 'abcde'


def test_c15_r1():
    # [R1/normal] Decodificação de uma frase curta sem espaços em letras minúsculas
    r = decode_shift('jxyjs')
    assert type(r).__name__ == 'str'
    assert r == 'esten'


def test_c16_r1():
    # [R1/normal] Decodificação de string com letras que atravessam o final do alfabeto (xyz)
    r = decode_shift('cde')
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c17_r1():
    # [R1/normal] Palavra composta apenas por letras do início do alfabeto cifradas
    r = decode_shift('fgh')
    assert type(r).__name__ == 'str'
    assert r == 'abc'


def test_c18_r1():
    # [R1/normal] Decodificação de palavra com letras mistas de ambos os lados do wrap-around
    r = decode_shift('uvwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'pqrstu'


def test_c19_r1():
    # [R1/invalida] Caractere fora de 'a'-'z' (maiúscula); comportamento não definido pelas regras, mantido como entrada de domínio estendido
    r = decode_shift('F')
    assert type(r).__name__ == 'str'
    assert r == 'u'


def test_c20_r1():
    # [R1/invalida] Espaço em branco dentro da string cifrada; fora do domínio de encode_shift
    r = decode_shift('f g')
    assert type(r).__name__ == 'str'
    assert r == 'aib'


def test_c21_r1():
    # [R1/invalida] Dígito na string cifrada; fora do domínio de encode_shift
    r = decode_shift('f1')
    assert type(r).__name__ == 'str'
    assert r == 'az'


def test_c23_r1():
    # [R1/normal] Palavra longa cifrada para verificar consistência em strings maiores
    r = decode_shift('mjqqtbtwqi')
    assert type(r).__name__ == 'str'
    assert r == 'helloworld'


def test_c24_r1():
    # [R1/normal] Decodificação de 'zz' cifrado (ambos os caracteres no limite superior)
    r = decode_shift('ee')
    assert type(r).__name__ == 'str'
    assert r == 'zz'
