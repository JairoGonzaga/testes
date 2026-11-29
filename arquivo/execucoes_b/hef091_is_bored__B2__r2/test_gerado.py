"""Testes gerados pela condição B2 (agente v2) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhuma frase começa com 'I'
    assert is_bored('Hello world') == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma frase começando com 'I' após frases delimitadas por '.'
    assert is_bored('The sky is blue. The sun is shining. I love this weather') == 1


def test_c3_r1():
    # [R1/normal] String vazia não possui frases, retorna 0
    assert is_bored('') == 0


def test_c4_r1():
    # [R1/normal] Frase única começando com 'I' sem delimitador final
    assert is_bored('I am bored') == 1


def test_c5_r1():
    # [R1/normal] Frase começando com 'I' sem delimitador, após outra frase terminada em '.'
    assert is_bored('It is raining. I am bored') == 1


def test_c6_r1():
    # [R1/normal] Frases delimitadas por '?' com início 'I'
    assert is_bored('Are you there? I am here? I think so') == 2


def test_c7_r1():
    # [R1/normal] Frases delimitadas por '!' com início 'I'
    assert is_bored('Wow! I cannot believe it! I am amazed!') == 3


def test_c8_r1():
    # [R1/normal] Mistura de delimitadores '.', '?' e '!' com duas frases iniciadas por 'I'
    assert is_bored('I left. Did you? I know! I wonder.') == 3


def test_c9_r1():
    # [R1/normal] Palavra 'I' no meio da frase não conta como boredom
    assert is_bored('Today I went home.') == 0


def test_c10_r1():
    # [R1/normal] Palavra 'I' apenas dentro de outra palavra no início da frase (ex.: 'Ice') não conta
    assert is_bored('Ice is cold. Ideas flow.') == 0


def test_c11_r1():
    # [R1/normal] Frase que começa com 'It' (palavra iniciada por 'I' mas diferente de 'I') não conta
    assert is_bored('It is late. It rains.') == 0


def test_c12_r1():
    # [R1/normal] Várias frases consecutivas sem início 'I' seguidas de uma com 'I'
    assert is_bored('We run. You jump. They sit. I stand.') == 1


def test_c13_r1():
    # [R1/normal] Todas as frases começam com 'I' retorna a contagem total
    assert is_bored('I run. I jump. I sit.') == 3


def test_c14_r1():
    # [R1/normal] Delimitadores consecutivos sem palavras entre eles não geram frase extra
    assert is_bored('I run... I jump!!') == 2


def test_c15_r1():
    # [R1/fronteira] String contendo apenas 'I' sem delimitador conta como uma frase
    assert is_bored('I') == 1


def test_c16_r1():
    # [R1/fronteira] String contendo apenas um delimitador não possui frases com palavras
    assert is_bored('.') == 0


def test_c17_r1():
    # [R1/fronteira] 'I' seguido de delimitador sem outras palavras conta como frase iniciada por 'I'
    assert is_bored('I.') == 1


def test_c18_r1():
    # [R1/fronteira] Espaços antes da palavra 'I' no início da frase ainda contam como início de frase com 'I'
    assert is_bored('The end.   I begin') == 1


def test_c19_r1():
    # [R1/fronteira] Palavra 'i' minúscula não é a palavra 'I' e não conta
    assert is_bored('i am here. i see.') == 0


def test_c20_r1():
    # [R1/invalida] Entrada None não é uma string de palavras
    with pytest.raises(TypeError):
        is_bored(None)


def test_c21_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é uma string de palavras
    with pytest.raises(TypeError):
        is_bored(123)
