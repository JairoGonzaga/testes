"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'test' com vogais e consoantes minúsculas
    r = encode('test')
    assert type(r).__name__ == 'str'
    assert r == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras
    r = encode('This is a message')
    assert type(r).__name__ == 'str'
    assert r == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] Mensagem com apenas uma vogal minúscula 'a' (a->c, troca de caixa para maiúscula)
    r = encode('a')
    assert type(r).__name__ == 'str'
    assert r == 'C'


def test_c4_r1():
    # [R1/normal] Vogal maiúscula 'A' deve trocar caixa para minúscula e ser substituída por 'C'
    r = encode('A')
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c5_r1():
    # [R1/normal] Vogal 'e' deve virar 'G' (dois passos à frente) em caixa maiúscula
    r = encode('e')
    assert type(r).__name__ == 'str'
    assert r == 'G'


def test_c6_r1():
    # [R1/normal] Vogal 'i' deve virar 'K' após troca de caixa
    r = encode('i')
    assert type(r).__name__ == 'str'
    assert r == 'K'


def test_c7_r1():
    # [R1/normal] Vogal 'o' deve virar 'Q' após troca de caixa
    r = encode('o')
    assert type(r).__name__ == 'str'
    assert r == 'Q'


def test_c8_r1():
    # [R1/normal] Vogal 'u' deve virar 'W' após troca de caixa
    r = encode('u')
    assert type(r).__name__ == 'str'
    assert r == 'W'


def test_c9_r1():
    # [R1/fronteira] Consoante 'y' não é vogal: só troca de caixa (Y)
    r = encode('y')
    assert type(r).__name__ == 'str'
    assert r == 'Y'


def test_c10_r1():
    # [R1/fronteira] Letra 'z' (último caractere do alfabeto) só troca de caixa
    r = encode('z')
    assert type(r).__name__ == 'str'
    assert r == 'Z'


def test_c12_r1():
    # [R1/fronteira] Vogal 'u' é a última vogal, cujo deslocamento de dois passos ultrapassa o fim do alfabeto (w)
    r = encode('U')
    assert type(r).__name__ == 'str'
    assert r == 'w'


def test_c13_r1():
    # [R1/normal] Todas as cinco vogais minúsculas em sequência
    r = encode('aeiou')
    assert type(r).__name__ == 'str'
    assert r == 'CGKQW'


def test_c14_r1():
    # [R1/normal] Todas as cinco vogais maiúsculas em sequência
    r = encode('AEIOU')
    assert type(r).__name__ == 'str'
    assert r == 'cgkqw'


def test_c15_r1():
    # [R1/normal] Somente consoantes: deve apenas inverter a caixa de cada letra
    r = encode('bcd')
    assert type(r).__name__ == 'str'
    assert r == 'BCD'


def test_c16_r1():
    # [R1/normal] Mistura de caixa com vogais e consoantes
    r = encode('HeLLo')
    assert type(r).__name__ == 'str'
    assert r == 'hGllQ'


def test_c17_r1():
    # [R1/fronteira] String vazia: nenhuma letra, resultado deve ser vazio
    r = encode('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c18_r1():
    # [R1/fronteira] Mensagem de um único caractere consoante
    r = encode('b')
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c19_r1():
    # [R1/normal] Palavra com vogais repetidas consecutivas
    r = encode('aa')
    assert type(r).__name__ == 'str'
    assert r == 'CC'


def test_c20_r1():
    # [R1/normal] Palavra curta em maiúsculas com vogais e consoantes
    r = encode('ABC')
    assert type(r).__name__ == 'str'
    assert r == 'cbc'


def test_c21_r1():
    # [R1/normal] Mensagem com espaços e pontuação ausente, apenas letras e espaço entre palavras
    r = encode('a b c')
    assert type(r).__name__ == 'str'
    assert r == 'C B C'


def test_c22_r1():
    # [R1/normal] Palavra 'hello' com vogais em posições variadas
    r = encode('hello')
    assert type(r).__name__ == 'str'
    assert r == 'HGLLQ'


def test_c23_r1():
    # [R1/normal] Palavra 'xyz' sem vogais, apenas troca de caixa
    r = encode('xyz')
    assert type(r).__name__ == 'str'
    assert r == 'XYZ'


def test_c24_r1():
    # [R1/normal] Vogal 'o' minúscula isolada em palavra com consoantes
    r = encode('mov')
    assert type(r).__name__ == 'str'
    assert r == 'MQV'
