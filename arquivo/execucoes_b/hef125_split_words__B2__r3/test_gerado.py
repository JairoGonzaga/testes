"""Testes gerados pela condição B2 (agente v2) para hef125_split_words."""

import math

import pytest

from alvo import split_words


def test_c1_r1():
    # [R1/normal] Texto separado por espaço deve ser dividido em palavras por espaço, mantendo pontuação
    assert split_words('Hello world!') == ['Hello', 'world!']


def test_c2_r1():
    # [R1/normal] Vários espaços/palavras separadas por espaço simples são todas divididas
    assert split_words('one two three four') == ['one', 'two', 'three', 'four']


def test_c3_r1():
    # [R1/normal] Whitespace de tabulação e quebra de linha também conta como separador (whitespace)
    assert split_words('alpha\tbeta\ngamma') == ['alpha', 'beta', 'gamma']


def test_c4_r1():
    # [R1/normal] Espaços múltiplos consecutivos não geram palavras vazias
    assert split_words('a  b   c') == ['a', 'b', 'c']


def test_c5_r1():
    # [R1/normal] Espaço à esquerda/direita: a divisão por whitespace não deve produzir strings vazias nas bordas
    assert split_words('  hello world  ') == ['hello', 'world']


def test_c6_r1():
    # [R1/fronteira] Uma única palavra sem whitespace nem vírgula é tratada no ramo de vírgulas/letras, não como lista de uma palavra; aqui com um espaço apenas no final tem whitespace, deve dividir
    assert split_words('word ') == ['word']


def test_c7_r1():
    # [R1/normal] Prioridade: havendo whitespace, divide por whitespace mesmo que existam vírgulas
    assert split_words('Hello, world, again') == ['Hello,', 'world,', 'again']


def test_c8_r1():
    # [R1/normal] Sem whitespace, com vírgulas: divide por vírgula
    assert split_words('Hello,world!') == ['Hello', 'world!']


def test_c9_r1():
    # [R1/normal] Sem whitespace, múltiplas vírgulas: divide em cada vírgula
    assert split_words('a,b,c,d') == ['a', 'b', 'c', 'd']


def test_c10_r1():
    # [R1/fronteira] Vírgula no início sem whitespace: gera primeiro elemento vazio conforme split por vírgula
    assert split_words(',abc') == ['', 'abc']


def test_c11_r1():
    # [R1/fronteira] Vírgula no fim sem whitespace: gera último elemento vazio conforme split por vírgula
    assert split_words('abc,') == ['abc', '']


def test_c12_r1():
    # [R1/fronteira] Apenas uma vírgula sem whitespace
    assert split_words(',') == ['', '']


def test_c13_r1():
    # [R1/normal] Vírgulas consecutivas sem whitespace geram elementos vazios
    assert split_words('a,,b') == ['a', '', 'b']


def test_c14_r1():
    # [R1/fronteira] Palavra sem whitespace e sem vírgula: ramo de contagem de letras minúsculas de ordem ímpar; 'a' (0, par) não conta, 'b' (1, ímpar) conta
    assert split_words('b') == 1


def test_c15_r1():
    # [R1/normal] Exemplo da especificação: 'abcdef' tem letras de índice ímpar b,d,f = 3
    assert split_words('abcdef') == 3


def test_c16_r1():
    # [R1/fronteira] Letra 'a' isolada (índice 0, par): contagem 0
    assert split_words('a') == 0


def test_c17_r1():
    # [R1/fronteira] Letra 'z' isolada (índice 25, ímpar): contagem 1
    assert split_words('z') == 1


def test_c18_r1():
    # [R1/normal] Alfabeto completo minúsculo: letras de índice ímpar são b,d,f,...,z = 13
    assert split_words('abcdefghijklmnopqrstuvwxyz') == 13


def test_c19_r1():
    # [R1/normal] Somente letras minúsculas de índice par (a,c,e): contagem 0
    assert split_words('ace') == 0


def test_c20_r1():
    # [R1/normal] Maiúsculas e dígitos não são letras minúsculas e não contam; apenas 'b' conta
    assert split_words('BXY9b!') == 1


def test_c21_r1():
    # [R1/normal] Cadeia vazia sem whitespace nem vírgula: nenhuma letra, contagem 0
    assert split_words('') == 0


def test_c22_r1():
    # [R1/normal] Somente um caractere de whitespace: divide por whitespace resultando em strings vazias ou lista vazia
    assert split_words(' ') == []


def test_c23_r1():
    # [R1/invalida] Entrada não-string (None) deve levantar exceção
    with pytest.raises(AttributeError):
        split_words(None)


def test_c24_r1():
    # [R1/invalida] Entrada numérica não é string válida para a função
    with pytest.raises(AttributeError):
        split_words(12345)
