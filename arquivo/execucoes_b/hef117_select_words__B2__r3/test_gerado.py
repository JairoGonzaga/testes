"""Testes gerados pela condição B2 (agente v2) para hef117_select_words."""

import math

import pytest

from alvo import select_words


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: palavras com exatamente 4 consoantes em 'Mary had a little lamb' retorna apenas 'little' ('little' tem l,t,t,l = 4 consoantes)
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: 3 consoantes em 'Mary had a little lamb' retorna 'Mary' e 'lamb', preservando a ordem de aparição
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: nenhuma palavra de 'simple white space' tem exatamente 2 consoantes, retorno vazio
    assert select_words('simple white space', 2) == []


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: 4 consoantes em 'Hello world' retorna 'world'
    assert select_words('Hello world', 4) == ['world']


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: 3 consoantes em 'Uncle sam' retorna 'Uncle' ('Uncle' tem n,c,l = 3); 'sam' tem 2 e não entra
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_c6_r1():
    # [R1/normal] String vazia deve retornar lista vazia para qualquer n
    assert select_words('', 3) == []


def test_c7_r1():
    # [R1/normal] String vazia com n=0 também retorna lista vazia
    assert select_words('', 0) == []


def test_c8_r1():
    # [R1/fronteira] n=0: palavras sem consoantes (apenas vogais) devem ser selecionadas
    assert select_words('a e i o u', 0) == ['a', 'e', 'i', 'o', 'u']


def test_c9_r1():
    # [R1/normal] n=0 em palavras que contêm consoantes não seleciona nenhuma
    assert select_words('Hello world', 0) == []


def test_c10_r1():
    # [R1/fronteira] n=0 com palavra só de vogais no meio de palavras com consoantes
    assert select_words('bca aei xyz', 0) == ['aei']


def test_c11_r1():
    # [R1/fronteira] Palavra com exatamente n consoantes (limite inferior de contagem) é incluída
    assert select_words('bcd', 3) == ['bcd']


def test_c12_r1():
    # [R1/fronteira] Palavra com n-1 consoantes não é incluída (lado abaixo do limite)
    assert select_words('bc', 3) == []


def test_c13_r1():
    # [R1/fronteira] Palavra com n+1 consoantes não é incluída (lado acima do limite)
    assert select_words('bcdf', 3) == []


def test_c14_r1():
    # [R1/normal] Vogais não contam como consoantes: 'aeiou' tem 0 consoantes e não entra com n=1
    assert select_words('aeiou', 1) == []


def test_c15_r1():
    # [R1/normal] Vogais maiúsculas não contam como consoantes: 'AEIOU' tem 0 consoantes
    assert select_words('AEIOU bcd', 0) == ['AEIOU']


def test_c16_r1():
    # [R1/normal] Consoantes maiúsculas contam como consoantes: 'BCD' tem 3
    assert select_words('BCD xyz', 3) == ['BCD', 'xyz']


def test_c17_r1():
    # [R1/normal] Ordem de aparição é preservada entre várias palavras que atendem ao critério
    assert select_words('bcd fgh jkl', 3) == ['bcd', 'fgh', 'jkl']


def test_c18_r1():
    # [R1/normal] Palavras de mesmo comprimento mas contagens de consoantes diferentes são filtradas corretamente
    assert select_words('abc aaa bbb', 2) == ['abc']


def test_c19_r1():
    # [R1/normal] Espaços múltiplos entre palavras não geram palavras vazias no resultado
    assert select_words('bcd   fgh', 3) == ['bcd', 'fgh']


def test_c20_r1():
    # [R1/normal] String com apenas espaços não contém palavras, retorna lista vazia
    assert select_words('   ', 1) == []


def test_c21_r1():
    # [R1/normal] Nenhuma palavra atende ao critério em string não vazia retorna lista vazia
    assert select_words('aaa eee', 2) == []


def test_c22_r1():
    # [R1/normal] Uma única palavra que atende ao critério é retornada como lista de um elemento
    assert select_words('strength', 6) == ['strength']


def test_c23_r1():
    # [R1/normal] Todas as palavras atendem ao critério, todas são retornadas na ordem original
    assert select_words('bb cc dd', 2) == ['bb', 'cc', 'dd']
