"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef091_is_bored."""

import math

import pytest

from alvo import is_bored


def test_c1_r1():
    # [R1/normal] Exemplo da docstring sem frases iniciadas por 'I' deve retornar 0
    r = is_bored('Hello world')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com uma frase iniciada por 'I' deve retornar 1
    r = is_bored('The sky is blue. The sun is shining. I love this weather')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c3_r1():
    # [R1/normal] String única iniciada por 'I' sem delimitador final conta como uma boredom
    r = is_bored('I am bored')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c4_r1():
    # [R1/normal] Duas frases iniciadas por 'I' separadas por '.' devem contar 2
    r = is_bored('I am here. I am bored.')
    assert type(r).__name__ == 'int'
    assert r == 2


def test_c5_r1():
    # [R1/normal] Frase iniciada por 'I' terminada em '?' deve ser contada
    r = is_bored('Do you know me? I know you.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c6_r1():
    # [R1/normal] Frase iniciada por 'I' terminada em '!' deve ser contada
    r = is_bored('I won! You lost.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c7_r1():
    # [R1/normal] Delimitadores '.', '?' e '!' misturados com três frases iniciadas por 'I' devem contar 3
    r = is_bored('I go. I stay? I run!')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c8_r1():
    # [R1/normal] Palavra 'I' no meio da frase, e não no início, não deve ser contada
    r = is_bored('Today I am happy. Tomorrow we travel.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c9_r1():
    # [R1/normal] Palavra começando com 'I' mas que não é a palavra 'I' (ex.: 'Input') não deve ser contada
    r = is_bored('Input data is ready. Output follows.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c10_r1():
    # [R1/fronteira] Frase iniciada por 'I' imediatamente após delimitador sem espaço
    r = is_bored('Yes.I am ready.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c11_r1():
    # [R1/fronteira] Vários delimitadores consecutivos entre frases não devem gerar contagem extra
    r = is_bored('Wait... I am late!!')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c12_r1():
    # [R1/fronteira] Espaços extras antes de 'I' no início de frase ainda contam como frase iniciada por 'I'
    r = is_bored('It rains.   I stay home.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c13_r1():
    # [R1/fronteira] String com apenas delimitadores não contém frases iniciadas por 'I'
    r = is_bored('...')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c14_r1():
    # [R1/fronteira] Palavra 'I' seguida de delimitador (frase de uma palavra) deve ser contada
    r = is_bored('I.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c15_r1():
    # [R1/fronteira] Diferença de caixa: 'i' minúsculo no início de frase não é a palavra 'I' e não deve ser contado
    r = is_bored('i am here. we go.')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c16_r1():
    # [R1/fronteira] Frase vazia entre delimitadores não deve ser contada
    r = is_bored('. I win.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c17_r1():
    # [R1/normal] Muitas frases, apenas algumas iniciadas por 'I', para verificar contagem correta
    r = is_bored('I am. You are. I was. They were. I will. We are.')
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c18_r1():
    # [R1/invalida] String vazia não contém frases e deve retornar 0
    r = is_bored('')
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c19_r1():
    # [R1/normal] Palavra 'I' após delimitador '!' seguido de espaço deve ser contada
    r = is_bored('Stop! I need air.')
    assert type(r).__name__ == 'int'
    assert r == 1


def test_c20_r1():
    # [R1/normal] Frase iniciada por 'I' seguida de texto sem delimitador final, após outra frase terminada em '.'
    r = is_bored('It is over. I cannot continue')
    assert type(r).__name__ == 'int'
    assert r == 1
