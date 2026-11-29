"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'test' com troca de caso e substituição de vogais
    r = encode('test')
    assert type(r).__name__ == 'str'
    assert r == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras
    r = encode('This is a message')
    assert type(r).__name__ == 'str'
    assert r == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] String vazia não deve produzir saída
    r = encode('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] Única letra minúscula consoante: apenas troca de caso
    r = encode('b')
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c5_r1():
    # [R1/normal] Única letra maiúscula consoante: apenas troca de caso
    r = encode('B')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c6_r1():
    # [R1/normal] Única vogal minúscula 'a' deve virar 'C' maiúsculo
    r = encode('a')
    assert type(r).__name__ == 'str'
    assert r == 'C'


def test_c7_r1():
    # [R1/normal] Vogal maiúscula 'A' deve virar 'c' minúsculo
    r = encode('A')
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c8_r1():
    # [R1/fronteira] Vogal 'u' (última vogal): avanço de 2 cruza o fim do alfabeto e deve ser testado com 'w'
    r = encode('u')
    assert type(r).__name__ == 'str'
    assert r == 'W'


def test_c9_r1():
    # [R1/fronteira] Vogal 'o' é a penúltima vogal, avança para 'q'
    r = encode('o')
    assert type(r).__name__ == 'str'
    assert r == 'Q'


def test_c10_r1():
    # [R1/fronteira] Vogal 'i' avança duas posições para 'k'
    r = encode('i')
    assert type(r).__name__ == 'str'
    assert r == 'K'


def test_c11_r1():
    # [R1/fronteira] Consoante 'y' (logo após a última vogal) não deve ser substituída, apenas trocar caso
    r = encode('y')
    assert type(r).__name__ == 'str'
    assert r == 'Y'


def test_c12_r1():
    # [R1/fronteira] Consoante 'z' no limite final do alfabeto, sem vogal envolvida
    r = encode('z')
    assert type(r).__name__ == 'str'
    assert r == 'Z'


def test_c13_r1():
    # [R1/fronteira] Consoante 'Z' maiúscula no limite final, apenas troca de caso
    r = encode('Z')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c14_r1():
    # [R1/normal] Palavra com todas as vogais minúsculas em sequência
    r = encode('aeiou')
    assert type(r).__name__ == 'str'
    assert r == 'CGKQW'


def test_c15_r1():
    # [R1/normal] Palavra com todas as vogais maiúsculas em sequência
    r = encode('AEIOU')
    assert type(r).__name__ == 'str'
    assert r == 'cgkqw'


def test_c16_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas em palavra curta
    r = encode('HeLLo')
    assert type(r).__name__ == 'str'
    assert r == 'hGllQ'


def test_c17_r1():
    # [R1/normal] Palavra com apenas consoantes não deve sofrer substituição de letras
    r = encode('bcd')
    assert type(r).__name__ == 'str'
    assert r == 'BCD'


def test_c18_r1():
    # [R1/normal] Palavra curta com vogal repetida
    r = encode('aa')
    assert type(r).__name__ == 'str'
    assert r == 'CC'


def test_c19_r1():
    # [R1/normal] Uma única letra maiúscula vogal 'E' deve virar 'g' minúsculo
    r = encode('E')
    assert type(r).__name__ == 'str'
    assert r == 'g'


def test_c20_r1():
    # [R1/normal] Palavra curta de vogais e consoantes alternadas
    r = encode('abc')
    assert type(r).__name__ == 'str'
    assert r == 'CBC'


def test_c21_r1():
    # [R1/invalida] Entrada contendo dígitos: regra assume apenas letras, comportamento fora de escopo, mas testar uma string com números não é definido
    r = encode('a1b')
    assert type(r).__name__ == 'str'
    assert r == 'C1B'


def test_c22_r1():
    # [R1/normal] Frase com pontuação de espaço simples entre letras
    r = encode('a b')
    assert type(r).__name__ == 'str'
    assert r == 'C B'
