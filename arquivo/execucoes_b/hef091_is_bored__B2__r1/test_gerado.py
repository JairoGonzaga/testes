"""Testes gerados pela condição B2 (agente v2) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhuma frase começa com 'I' (string sem sentenças iniciadas por I)
    assert is_bored('Hello world') == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma frase iniciada por 'I' após frases delimitadas por '.'
    assert is_bored('The sky is blue. The sun is shining. I love this weather') == 1


def test_c3_r1():
    # [R1/normal] Única frase começando com 'I' sem delimitador final
    assert is_bored('I am bored') == 1


def test_c4_r1():
    # [R1/normal] Duas frases começando com 'I' delimitadas por '.'
    assert is_bored('I like cats. I like dogs.') == 2


def test_c5_r1():
    # [R1/normal] Delimitador '?' separa frases; frase iniciada por 'I' após '?'
    assert is_bored('Are you ok? I am not') == 1


def test_c6_r1():
    # [R1/normal] Delimitador '!' separa frases; frase iniciada por 'I' após '!'
    assert is_bored('Wow! I cannot believe it') == 1


def test_c7_r1():
    # [R1/normal] Mistura dos três delimitadores com duas frases iniciadas por 'I'
    assert is_bored('I am here! Is it? I think so. I know') == 3


def test_c8_r1():
    # [R1/normal] Palavra 'I' no meio de uma frase não conta como boredom
    assert is_bored('Today I went out. Nothing happened.') == 0


def test_c9_r1():
    # [R1/normal] Palavra começando com 'I' (ex.: 'Ice') não é a palavra 'I' e não conta
    assert is_bored('Ice is cold. Interesting stuff here.') == 0


def test_c10_r1():
    # [R1/normal] Palavra 'I' em minúscula não deve contar como início de frase
    assert is_bored('i think this is wrong. it is fine.') == 0


def test_c11_r1():
    # [R1/normal] Frase começando com 'I' seguida de vários espaços antes da próxima frase
    assert is_bored('It rains.   I stay home.   I read.') == 2


def test_c12_r1():
    # [R1/normal] Todas as frases começam com 'I'
    assert is_bored('I run. I jump. I swim. I sleep.') == 4


def test_c13_r1():
    # [R1/normal] Nenhuma frase começa com 'I' em um texto longo com vários delimitadores
    assert is_bored('You are great. They are fine! We are here? She is there.') == 0


def test_c14_r1():
    # [R1/fronteira] String com apenas a palavra 'I'
    assert is_bored('I') == 1


def test_c15_r1():
    # [R1/fronteira] String vazia não possui frases com boredom
    assert is_bored('') == 0


def test_c16_r1():
    # [R1/fronteira] Apenas delimitadores, sem palavras
    assert is_bored('...?!') == 0


def test_c17_r1():
    # [R1/fronteira] 'I' imediatamente após delimitador sem espaço ainda inicia frase
    assert is_bored('Done.I am next') == 1


def test_c18_r1():
    # [R1/fronteira] Frase começando com 'I' seguida de pontuação diferente (vírgula) não é delimitador: 'I' não inicia nova frase
    assert is_bored('Yes, I think, so') == 0


def test_c19_r1():
    # [R1/invalida] Entrada None não é uma string de palavras
    with pytest.raises(TypeError):
        is_bored(None)


def test_c20_r1():
    # [R1/invalida] Entrada numérica não é uma string
    with pytest.raises(TypeError):
        is_bored(123)
