"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'test' (troca de caixa e substituição de vogais)
    r = encode('test')
    assert type(r).__name__ == 'str'
    assert r == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e múltiplas palavras
    r = encode('This is a message')
    assert type(r).__name__ == 'str'
    assert r == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/fronteira] String vazia: nenhuma letra, resultado deve ser vazio
    r = encode('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c4_r1():
    # [R1/normal] Apenas uma consoante minúscula: só troca de caixa
    r = encode('b')
    assert type(r).__name__ == 'str'
    assert r == 'B'


def test_c5_r1():
    # [R1/normal] Apenas uma consoante maiúscula: só troca de caixa
    r = encode('B')
    assert type(r).__name__ == 'str'
    assert r == 'b'


def test_c6_r1():
    # [R1/normal] Vogal minúscula 'a' deve virar 'C' maiúscula (a+2)
    r = encode('a')
    assert type(r).__name__ == 'str'
    assert r == 'C'


def test_c7_r1():
    # [R1/normal] Vogal maiúscula 'A' deve virar 'C' minúscula (a+2, caixa trocada)
    r = encode('A')
    assert type(r).__name__ == 'str'
    assert r == 'c'


def test_c8_r1():
    # [R1/fronteira] Vogal 'u' no limite final do alfabeto: deslocamento de 2 vai além de 'z'
    r = encode('u')
    assert type(r).__name__ == 'str'
    assert r == 'W'


def test_c9_r1():
    # [R1/fronteira] Vogal 'U' maiúscula no limite final do alfabeto
    r = encode('U')
    assert type(r).__name__ == 'str'
    assert r == 'w'


def test_c10_r1():
    # [R1/fronteira] Vogal 'o' próxima ao fim do alfabeto (o+2 = 'q')
    r = encode('o')
    assert type(r).__name__ == 'str'
    assert r == 'Q'


def test_c11_r1():
    # [R1/fronteira] Consoante 'y' no limite final: não é vogal, só troca de caixa
    r = encode('y')
    assert type(r).__name__ == 'str'
    assert r == 'Y'


def test_c12_r1():
    # [R1/fronteira] Consoante 'z' no limite final: só troca de caixa
    r = encode('z')
    assert type(r).__name__ == 'str'
    assert r == 'Z'


def test_c13_r1():
    # [R1/fronteira] Consoante 'Z' maiúscula: só troca de caixa
    r = encode('Z')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c14_r1():
    # [R1/normal] Vogal 'e' minúscula (e+2 = 'g')
    r = encode('e')
    assert type(r).__name__ == 'str'
    assert r == 'G'


def test_c15_r1():
    # [R1/normal] Vogal 'i' minúscula (i+2 = 'k')
    r = encode('i')
    assert type(r).__name__ == 'str'
    assert r == 'K'


def test_c16_r1():
    # [R1/normal] Vogais em sequência 'aeiou' para verificar todas as substituições
    r = encode('aeiou')
    assert type(r).__name__ == 'str'
    assert r == 'CGKQW'


def test_c17_r1():
    # [R1/normal] Vogais maiúsculas em sequência 'AEIOU'
    r = encode('AEIOU')
    assert type(r).__name__ == 'str'
    assert r == 'cgkqw'


def test_c18_r1():
    # [R1/normal] Mistura de caixas com vogais e consoantes
    r = encode('HeLLo WoRLd')
    assert type(r).__name__ == 'str'
    assert r == 'hGllQ wQrlD'


def test_c19_r1():
    # [R1/normal] Palavra composta apenas de consoantes: apenas troca de caixa
    r = encode('bcdf')
    assert type(r).__name__ == 'str'
    assert r == 'BCDF'


def test_c20_r1():
    # [R1/normal] Alfabeto completo minúsculo: verifica todas as letras
    r = encode('abcdefghijklmnopqrstuvwxyz')
    assert type(r).__name__ == 'str'
    assert r == 'CBCDGFGHKJKLMNQPQRSTWVWXYZ'


def test_c21_r1():
    # [R1/normal] Alfabeto completo maiúsculo
    r = encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    assert type(r).__name__ == 'str'
    assert r == 'cbcdgfghkjklmnqpqrstwvwxyz'


def test_c22_r1():
    # [R1/normal] Palavra com vogais repetidas consecutivas
    r = encode('aa')
    assert type(r).__name__ == 'str'
    assert r == 'CC'


def test_c23_r1():
    # [R1/invalida] Entrada com dígitos: fora do domínio ('Assume only letters'), comportamento não definido
    r = encode('123')
    assert type(r).__name__ == 'str'
    assert r == '123'


def test_c24_r1():
    # [R1/normal] Palavra curta 'ab' com vogal no início
    r = encode('ab')
    assert type(r).__name__ == 'str'
    assert r == 'CB'


def test_c25_r1():
    # [R1/normal] Vogal no final da palavra 'bo'
    r = encode('bo')
    assert type(r).__name__ == 'str'
    assert r == 'BQ'
