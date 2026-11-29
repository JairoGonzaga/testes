"""Testes gerados pela condição B2 (agente v2) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: três grupos com espaços entre eles
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo balanceado simples
    assert separate_paren_groups('()') == ['()']


def test_c3_r1():
    # [R1/normal] Um único grupo com aninhamento profundo
    assert separate_paren_groups('((()))') == ['((()))']


def test_c4_r1():
    # [R1/normal] Dois grupos sem espaços entre eles
    assert separate_paren_groups('()()') == ['()', '()']


def test_c5_r1():
    # [R1/normal] Dois grupos aninhados sem espaços
    assert separate_paren_groups('(())()') == ['(())', '()']


def test_c6_r1():
    # [R1/normal] Grupos separados por múltiplos espaços
    assert separate_paren_groups('(())     ()') == ['(())', '()']


def test_c7_r1():
    # [R1/normal] Espaços no início e no fim da entrada são ignorados
    assert separate_paren_groups('  ( )  ') == ['()']


def test_c8_r1():
    # [R1/normal] Espaços dentro de um grupo são removidos do resultado
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_c9_r1():
    # [R1/normal] Grupo com aninhamento misto e filhos múltiplos
    assert separate_paren_groups('(()())') == ['(()())']


def test_c10_r1():
    # [R1/normal] Vários grupos de tamanhos variados
    assert separate_paren_groups('() (()) ((())) ()') == ['()', '(())', '((()))', '()']


def test_c11_r1():
    # [R1/normal] Grupos de mesmo conteúdo repetidos são todos retornados
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_c12_r1():
    # [R1/normal] Entrada com grupos aninhados em sequência com espaços entre todos
    assert separate_paren_groups('( ) ( ) ( )') == ['()', '()', '()']


def test_c13_r1():
    # [R1/fronteira] Entrada vazia não contém grupos e devolve lista vazia
    assert separate_paren_groups('') == []


def test_c14_r1():
    # [R1/fronteira] Entrada composta apenas por espaços devolve lista vazia
    assert separate_paren_groups('     ') == []


def test_c15_r1():
    # [R1/fronteira] Grupo de profundidade 1 é o menor grupo válido
    assert separate_paren_groups('()') == ['()']


def test_c16_r1():
    # [R1/fronteira] Grupo com profundidade 2 logo acima do limite mínimo
    assert separate_paren_groups('(())') == ['(())']


def test_c17_r1():
    # [R1/fronteira] Espaço entre parênteses de abertura e fechamento de um mesmo par não separa grupos
    assert separate_paren_groups('(  )') == ['()']


def test_c18_r1():
    # [R1/fronteira] Grupos adjacentes sem espaço entre o fim de um e o início do outro são separados corretamente
    assert separate_paren_groups('(()())(())') == ['(()())', '(())']


def test_c19_r1():
    # [R1/normal] Grupo que contém vários níveis de aninhamento seguido de grupo simples
    assert separate_paren_groups('((()())) ()') == ['((()()))', '()']


def test_c20_r1():
    # [R1/normal] Espaços em posições variadas entre grupos e dentro deles
    assert separate_paren_groups(' ( ( ) ) ( ) ') == ['(())', '()']
