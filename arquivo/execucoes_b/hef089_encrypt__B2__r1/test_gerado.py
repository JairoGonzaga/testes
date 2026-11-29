"""Testes gerados pela condição B2 (agente v2) para hef089_encrypt."""

import math

import pytest

from alvo import encrypt


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'hi' desloca cada letra 4 posições (2*2) para frente, resultando em 'lm'
    assert encrypt('hi') == 'lm'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com alfabeto inteiro de letras consecutivas: 'asdfghjkl' resulta em 'ewhjklnop'
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: 'gf' resulta em 'kj'
    assert encrypt('gf') == 'kj'


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'et' resulta em 'ix'
    assert encrypt('et') == 'ix'


def test_c5_r1():
    # [R1/normal] String vazia devolve string vazia
    assert encrypt('') == ''


def test_c6_r1():
    # [R1/normal] Caractere único 'a' desloca 4 posições para 'e'
    assert encrypt('a') == 'e'


def test_c7_r1():
    # [R1/normal] Letra 'z' deve dar a volta no alfabeto: z+4 = 'd'
    assert encrypt('z') == 'd'


def test_c8_r1():
    # [R1/fronteira] Letra 'w' é o último caso que não dá volta com deslocamento de 4: w+4 = 'a'
    assert encrypt('w') == 'a'


def test_c9_r1():
    # [R1/fronteira] Letra 'v' (uma antes de 'w') desloca para 'z', sem dar a volta
    assert encrypt('v') == 'z'


def test_c10_r1():
    # [R1/fronteira] Letra 'x' (uma depois de 'w') dá a volta: x+4 = 'b'
    assert encrypt('x') == 'b'


def test_c11_r1():
    # [R1/fronteira] Primeira letra 'a' com deslocamento de 4 chega a 'e', dentro do alfabeto
    assert encrypt('a') == 'e'


def test_c12_r1():
    # [R1/normal] Letras 'y' e 'z' juntas com volta: 'yz' resulta em 'cd'
    assert encrypt('yz') == 'cd'


def test_c13_r1():
    # [R1/normal] Palavra 'abc' desloca cada caractere: 'efg'
    assert encrypt('abc') == 'efg'


def test_c14_r1():
    # [R1/normal] Palavra 'xyz' inteira com volta: 'bcd'
    assert encrypt('xyz') == 'bcd'


def test_c15_r1():
    # [R1/normal] Alfabeto completo: cada letra desloca 4, produzindo 'efghijklmnopqrstuvwxyzabcd'
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


def test_c16_r1():
    # [R1/normal] Letras maiúsculas mantêm o caso? Não definido pelas regras; caso omitido. Teste com string minúscula 'hello' para verificar deslocamento de múltiplas letras: 'lipps'
    assert encrypt('hello') == 'lipps'


def test_c17_r1():
    # [R1/normal] Palavra com letras repetidas: 'aaa' resulta em 'eee'
    assert encrypt('aaa') == 'eee'


def test_c18_r1():
    # [R1/normal] Palavra 'zzz' com volta em todas as posições: 'ddd'
    assert encrypt('zzz') == 'ddd'


def test_c19_r1():
    # [R1/normal] Palavra 'mundo' desloca cada letra 4 posições: 'qyzsr'
    assert encrypt('mundo') == 'qyzsr'


def test_c20_r1():
    # [R1/normal] Palavra 'python' desloca cada letra 4 posições: 'tcxlrs'
    assert encrypt('python') == 'tcxlrs'


def test_c21_r1():
    # [R1/normal] Palavra 'teste' desloca cada letra 4 posições: 'xiwxi'
    assert encrypt('teste') == 'xiwxi'


def test_c22_r1():
    # [R1/normal] Palavra 'qwerty' desloca cada letra 4 posições com volta: 'uaivxc'
    assert encrypt('qwerty') == 'uaivxc'
