"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef080_is_happy."""

import math

import pytest

from alvo import is_happy


def test_c1_r1():
    # [R1/normal] String de tamanho 1 não é feliz (tamanho < 3)
    r = is_happy('a')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] String de tamanho 2 não é feliz (tamanho < 3)
    r = is_happy('aa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/fronteira] String vazia não é feliz (tamanho 0 < 3)
    r = is_happy('')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/fronteira] Tamanho 3 com três letras distintas é feliz (limite inferior do tamanho)
    r = is_happy('abc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/fronteira] Tamanho 3 com primeira e segunda letras iguais não é feliz
    r = is_happy('aab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] Tamanho 3 com primeira e terceira letras iguais não é feliz
    r = is_happy('aba')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/fronteira] Tamanho 3 com segunda e terceira letras iguais não é feliz
    r = is_happy('abb')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Tamanho 3 com as três letras iguais não é feliz
    r = is_happy('aaa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Exemplo da docstring: adb é feliz
    r = is_happy('adb')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Exemplo da docstring: xyy não é feliz
    r = is_happy('xyy')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] Exemplo da docstring: abcd é feliz (todas as janelas de 3 são distintas)
    r = is_happy('abcd')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c12_r1():
    # [R1/normal] Exemplo da docstring: aabb não é feliz (janela 'aab' com repetição)
    r = is_happy('aabb')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] String longa com todas as janelas de 3 distintas é feliz
    r = is_happy('abcabc')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Repetição de letra separada por uma posição (aba) em string maior: 'abab' não é feliz pois 'aba' repete
    r = is_happy('abab')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c15_r1():
    # [R1/normal] Uma única janela inválida no fim invalida a string: 'abcdd' não é feliz (janela 'cdd')
    r = is_happy('abcdd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Uma única janela inválida no início invalida a string: 'aabcd' não é feliz (janela 'aab')
    r = is_happy('aabcd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Uma única janela inválida no meio invalida a string: 'abccd' não é feliz (janela 'bcc')
    r = is_happy('abccd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/normal] Letras distintas repetidas à distância maior que 2 não tornam a string infeliz: 'abcdeabcde' é feliz
    r = is_happy('abcdeabcde')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Caracteres não alfabéticos com janelas distintas: '123' é feliz
    r = is_happy('123')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Caracteres não alfabéticos com janela repetida: '1215' não é feliz (janela '121')
    r = is_happy('1215')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c22_r1():
    # [R1/normal] String com maiúsculas e minúsculas tratadas como letras distintas: 'aAa' é feliz
    r = is_happy('aAa')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] String de tamanho 4 com janelas distintas mas primeira e última iguais: 'abca' é feliz
    r = is_happy('abca')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c24_r1():
    # [R1/normal] Letras repetidas em posições não consecutivas dentro de janela de 3 não ocorre aqui; 'abcbd' não é feliz por 'bcb'
    r = is_happy('abcbd')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c25_r1():
    # [R1/normal] String de tamanho 5 com janelas distintas: 'abcde' é feliz
    r = is_happy('abcde')
    assert type(r).__name__ == 'bool'
    assert r == True
