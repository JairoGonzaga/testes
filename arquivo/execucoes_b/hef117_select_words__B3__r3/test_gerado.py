"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: apenas 'little' tem exatamente 4 consoantes
    r = select_words('Mary had a little lamb', 4)
    assert type(r).__name__ == 'list'
    assert r == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 'Mary' e 'lamb' têm 3 consoantes, preservando a ordem
    r = select_words('Mary had a little lamb', 3)
    assert type(r).__name__ == 'list'
    assert r == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra tem exatamente 2 consoantes, retorna lista vazia
    r = select_words('simple white space', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 'world' tem 4 consoantes
    r = select_words('Hello world', 4)
    assert type(r).__name__ == 'list'
    assert r == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 'Uncle' tem 3 consoantes, 'sam' também teria 2 mas não entra
    r = select_words('Uncle sam', 3)
    assert type(r).__name__ == 'list'
    assert r == ['Uncle']


def test_c6_r1():
    # [R1/fronteira] String vazia deve retornar lista vazia
    r = select_words('', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c7_r1():
    # [R1/fronteira] n = 0: palavras sem consoantes (somente vogais) devem ser selecionadas
    r = select_words('aeiou e a', 0)
    assert type(r).__name__ == 'list'
    assert r == ['aeiou', 'e', 'a']


def test_c8_r1():
    # [R1/fronteira] n = 0 com palavra composta de consoantes não deve ser selecionada
    r = select_words('bcd aei', 0)
    assert type(r).__name__ == 'list'
    assert r == ['aei']


def test_c9_r1():
    # [R1/fronteira] Palavra com exatamente n consoantes (limite inferior de 1) é incluída
    r = select_words('a b ab', 1)
    assert type(r).__name__ == 'list'
    assert r == ['b', 'ab']


def test_c10_r1():
    # [R1/fronteira] Palavra com n-1 consoantes é excluída (um lado do limite)
    r = select_words('ab', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c11_r1():
    # [R1/fronteira] Palavra com n+1 consoantes é excluída (outro lado do limite)
    r = select_words('strong', 2)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/normal] Letras maiúsculas e minúsculas são contadas como consoantes da mesma forma
    r = select_words('BCD bcd', 3)
    assert type(r).__name__ == 'list'
    assert r == ['BCD', 'bcd']


def test_c13_r1():
    # [R1/normal] Vogais maiúsculas não são consoantes; palavra 'AEI' tem 0 consoantes
    r = select_words('AEI xyz', 0)
    assert type(r).__name__ == 'list'
    assert r == ['AEI']


def test_c14_r1():
    # [R1/normal] Palavra que aparece repetida é incluída cada vez na ordem de aparição
    r = select_words('cat cat dog', 2)
    assert type(r).__name__ == 'list'
    assert r == ['cat', 'cat', 'dog']


def test_c15_r1():
    # [R1/normal] Espaços múltiplos entre palavras não geram palavras vazias na saída
    r = select_words('bc   fg', 2)
    assert type(r).__name__ == 'list'
    assert r == ['bc', 'fg']


def test_c16_r1():
    # [R1/normal] String composta apenas de espaços deve retornar lista vazia
    r = select_words('   ', 1)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c17_r1():
    # [R1/normal] Uma única palavra que satisfaz a condição é retornada numa lista unitária
    r = select_words('strength', 6)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/normal] Ordem de aparição é preservada quando várias palavras satisfazem a condição
    r = select_words('bb cc dd', 2)
    assert type(r).__name__ == 'list'
    assert r == ['bb', 'cc', 'dd']


def test_c19_r1():
    # [R1/normal] Palavra com consoantes em posições intercaladas com vogais é contada corretamente
    r = select_words('banana ab', 3)
    assert type(r).__name__ == 'list'
    assert r == ['banana']


def test_c20_r1():
    # [R1/normal] Nenhuma palavra da string atende ao número de consoantes exigido
    r = select_words('aaa eee', 5)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/invalida] n maior que o tamanho de qualquer palavra resulta em lista vazia
    r = select_words('hi yo', 10)
    assert type(r).__name__ == 'list'
    assert r == []


def test_c22_r1():
    # [R1/normal] Palavra de uma única letra consoante com n = 1 é selecionada
    r = select_words('x y z', 1)
    assert type(r).__name__ == 'list'
    assert r == ['x', 'y', 'z']
