"""Testes gerados pela condição B2 (agente v2) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: nenhuma frase começa com 'I' (string sem delimitadores)
    assert is_bored('Hello world') == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: uma frase final começa com 'I' após delimitadores '.'
    assert is_bored('The sky is blue. The sun is shining. I love this weather') == 1


def test_c3_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '.' e seguida de outra frase iniciada por 'I'
    assert is_bored('I am here. I am there.') == 2


def test_c4_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '?'
    assert is_bored('Is it? I think so.') == 1


def test_c5_r1():
    # [R1/normal] Frase iniciada por 'I' delimitada por '!'
    assert is_bored('Wow! I cannot believe it!') == 1


def test_c6_r1():
    # [R1/normal] Os três delimitadores ('.', '?', '!') juntos, alternando frases com e sem 'I'
    assert is_bored('I go. You stay? I run! She sleeps.') == 2


def test_c7_r1():
    # [R1/normal] Palavra 'I' apenas como primeira palavra da frase, não no meio dela
    assert is_bored('Today I went out. Then we ate.') == 0


def test_c8_r1():
    # [R1/normal] Palavra começando com 'I' (ex.: 'It') não deve contar como 'I'
    assert is_bored('It is raining. Ice melts.') == 0


def test_c9_r1():
    # [R1/normal] Frase começando com 'I' seguida de vírgula não é a palavra 'I' isolada? Caso omitido por ambiguidade
    assert is_bored('It is good.') == 0


def test_c10_r1():
    # [R1/normal] Várias frases consecutivas todas iniciadas por 'I'
    assert is_bored('I eat. I sleep. I dream. I wake.') == 4


def test_c11_r1():
    # [R1/normal] Nenhuma frase iniciada por 'I' em um texto longo com vários delimitadores
    assert is_bored('We walk. You talk! They run? She sings.') == 0


def test_c12_r1():
    # [R1/normal] Frase iniciada por 'I' sem delimitador final (última frase do texto)
    assert is_bored('The day ends. I rest') == 1


def test_c13_r1():
    # [R1/fronteira] Única palavra 'I' como texto inteiro
    assert is_bored('I') == 1


def test_c14_r1():
    # [R1/fronteira] Única palavra que não é 'I' como texto inteiro
    assert is_bored('You') == 0


def test_c15_r1():
    # [R1/fronteira] Texto vazio não possui frases, portanto zero tédios
    assert is_bored('') == 0


def test_c16_r1():
    # [R1/fronteira] Apenas delimitadores, sem palavras
    assert is_bored('...') == 0


def test_c17_r1():
    # [R1/fronteira] Delimitador seguido imediatamente de 'I' sem espaço
    assert is_bored('Go.I stay.') == 1


def test_c18_r1():
    # [R1/fronteira] Espaços à frente da palavra 'I' após delimitador
    assert is_bored('Go.   I stay.') == 1


def test_c19_r1():
    # [R1/fronteira] Palavra 'i' minúscula não é a palavra 'I' iniciando a frase
    assert is_bored('i am here. go away.') == 0


def test_c20_r1():
    # [R1/fronteira] Delimitadores repetidos ('!!!') não geram frases vazias que contem como tédio
    assert is_bored('I stop!!! I go.') == 2


def test_c21_r1():
    # [R1/invalida] Entrada None não é uma string
    with pytest.raises(TypeError):
        is_bored(None)


def test_c22_r1():
    # [R1/invalida] Entrada numérica não é uma string
    with pytest.raises(TypeError):
        is_bored(123)
