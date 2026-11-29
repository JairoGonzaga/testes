"""Testes gerados pela condição B2 (agente v2) para hef086_anti_shuffle."""

import math

import pytest

from alvo import anti_shuffle


def test_c1_r1():
    # [R1/normal] Palavra de uma única letra permanece igual
    assert anti_shuffle('a') == 'a'


def test_c2_r1():
    # [R1/normal] Palavra já em ordem ascendente ASCII permanece igual
    assert anti_shuffle('Hi') == 'Hi'


def test_c3_r1():
    # [R1/normal] Palavra desordenada tem seus caracteres ordenados por valor ASCII
    assert anti_shuffle('hello') == 'ehllo'


def test_c4_r1():
    # [R1/normal] Frase com palavras e pontuação: cada palavra ordenada, pontuação incluída na ordenação, espaços e ordem das palavras preservados
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_c5_r1():
    # [R1/normal] Ordenação ASCII: letras maiúsculas vêm antes das minúsculas
    assert anti_shuffle('aB') == 'Ba'


def test_c6_r1():
    # [R1/normal] Caracteres repetidos são ordenados mantendo a contagem
    assert anti_shuffle('banana') == 'aaabnn'


def test_c7_r1():
    # [R1/normal] Dígitos são ordenados por valor ASCII (0 antes de 9), com espaço separando as palavras
    assert anti_shuffle('9 8 7') == '9 8 7'


def test_c8_r1():
    # [R1/normal] Preservação de múltiplos espaços consecutivos entre palavras
    assert anti_shuffle('cba  fed') == 'abc  def'


def test_c9_r1():
    # [R1/normal] Espaço em branco no início e no fim da string é preservado
    assert anti_shuffle(' ba ') == ' ab '


def test_c10_r1():
    # [R1/normal] Várias palavras: ordem das palavras mantida e cada uma ordenada independentemente
    assert anti_shuffle('dcba hgfe lkji') == 'abcd efgh ijkl'


def test_c11_r1():
    # [R1/normal] Palavra já ordenada em uma frase permanece inalterada, enquanto a outra é ordenada
    assert anti_shuffle('abc zyx') == 'abc xyz'


def test_c12_r1():
    # [R1/normal] Caracteres não alfabéticos (símbolos) são ordenados pelo valor ASCII junto às letras
    assert anti_shuffle('b!a') == '!ab'


def test_c13_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert anti_shuffle('') == ''


def test_c14_r1():
    # [R1/fronteira] String composta somente de espaços retorna os mesmos espaços
    assert anti_shuffle('   ') == '   '


def test_c15_r1():
    # [R1/fronteira] Um único espaço entre duas palavras é preservado
    assert anti_shuffle('ba ab') == 'ab ab'


def test_c16_r1():
    # [R1/fronteira] Espaço entre letras é preservado na posição original, sem ser movido para dentro das palavras
    assert anti_shuffle('z a') == 'z a'


def test_c17_r1():
    # [R1/normal] Palavra com todos os caracteres idênticos permanece igual
    assert anti_shuffle('zzzz') == 'zzzz'


def test_c18_r1():
    # [R1/normal] Palavra totalmente em ordem decrescente é revertida para ordem ascendente
    assert anti_shuffle('zyxw') == 'wxyz'


def test_c19_r1():
    # [R1/normal] Palavras com acentos/caracteres não-ASCII são ordenados pelo valor de código (code point)
    assert anti_shuffle('éa') == 'aé'


def test_c20_r1():
    # [R1/invalida] Entrada não-string (inteiro) deve levantar exceção
    with pytest.raises(TypeError):
        anti_shuffle(123)


def test_c21_r1():
    # [R1/invalida] Entrada None deve levantar exceção
    with pytest.raises(TypeError):
        anti_shuffle(None)
