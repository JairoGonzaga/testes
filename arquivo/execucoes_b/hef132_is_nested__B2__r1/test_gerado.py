"""Testes gerados pela condição B2 (agente v2) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: colchetes aninhados válidos retornam True
    assert is_nested('[[]]') == True


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: subsequência válida com aninhamento após sequência de pares retorna True
    assert is_nested('[[][]]') == True


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: aninhamento seguido de abertura sem fechamento ainda contém subsequência aninhada válida
    assert is_nested('[[]][[') == True


def test_c4_r1():
    # [R1/normal] Exemplo da docstring: muitos fechamentos antes de aberturas, sem subsequência aninhada, retorna False
    assert is_nested('[]]]]]]][[[[[]') == False


def test_c5_r1():
    # [R1/normal] Exemplo da docstring: pares sequenciais sem aninhamento retornam False
    assert is_nested('[][]') == False


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: par único não possui subsequência aninhada, retorna False
    assert is_nested('[]') == False


def test_c7_r1():
    # [R1/normal] Aninhamento de três níveis retorna True
    assert is_nested('[[[]]]') == True


def test_c8_r1():
    # [R1/normal] Aninhamento no final da cadeia de pares sequenciais retorna True
    assert is_nested('[][[]]') == True


def test_c9_r1():
    # [R1/normal] Aninhamento no início seguido de par sequencial retorna True
    assert is_nested('[[]][]') == True


def test_c10_r1():
    # [R1/normal] Vários pares sequenciais sem nenhum aninhamento retornam False
    assert is_nested('[][][][]') == False


def test_c11_r1():
    # [R1/normal] Apenas aberturas, sem fechamentos, não formam subsequência válida aninhada, retorna False
    assert is_nested('[[[[') == False


def test_c12_r1():
    # [R1/normal] Apenas fechamentos, sem aberturas, retorna False
    assert is_nested(']]]]') == False


def test_c13_r1():
    # [R1/normal] Fechamento antes de abertura seguido de aninhamento válido posterior retorna True
    assert is_nested(']][[]]') == True


def test_c14_r1():
    # [R1/normal] Aninhamento ocorrendo após vários pares independentes retorna True
    assert is_nested('[][][[]]') == True


def test_c15_r1():
    # [R1/normal] Duas aberturas seguidas de dois fechamentos formam aninhamento e retornam True
    assert is_nested('[[]]') == True


def test_c16_r1():
    # [R1/normal] Par interno dentro de par externo com conteúdo extra à direita retorna True
    assert is_nested('[[]][]]') == True


def test_c17_r1():
    # [R1/fronteira] Entrada vazia não contém subsequência aninhada, retorna False
    assert is_nested('') == False


def test_c18_r1():
    # [R1/fronteira] Um único colchete de abertura não forma aninhamento, retorna False
    assert is_nested('[') == False


def test_c19_r1():
    # [R1/fronteira] Um único colchete de fechamento não forma aninhamento, retorna False
    assert is_nested(']') == False


def test_c20_r1():
    # [R1/fronteira] Menor entrada com aninhamento válido ('[[]]' tem 4 caracteres) retorna True, limite inferior do caso positivo
    assert is_nested('[[]]') == True


def test_c21_r1():
    # [R1/fronteira] Três caracteres com par e abertura extra, sem aninhamento, retorna False
    assert is_nested('[][') == False


def test_c22_r1():
    # [R1/fronteira] Três caracteres formando aninhamento incompleto, retorna False
    assert is_nested('[[]') == False


def test_c23_r1():
    # [R1/fronteira] Aninhamento de quatro níveis retorna True
    assert is_nested('[[[[]]]]') == True


def test_c24_r1():
    # [R1/invalida] Entrada None não é string, a função deve levantar TypeError ao processá-la
    with pytest.raises(TypeError):
        is_nested(None)
