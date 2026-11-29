"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com três grupos de tamanhos e aninhamentos diferentes, com espaços
    r = separate_paren_groups('( ) (( )) (( )( ))')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo simples sem espaços
    r = separate_paren_groups('()')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c3_r1():
    # [R1/normal] Um único grupo com aninhamento profundo
    r = separate_paren_groups('((()))')
    assert type(r).__name__ == 'list'
    assert r == ['((()))']


def test_c4_r1():
    # [R1/normal] Dois grupos separados sem espaços entre eles
    r = separate_paren_groups('()()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()']


def test_c5_r1():
    # [R1/normal] Dois grupos com aninhamento, separados por espaço
    r = separate_paren_groups('(()) ()')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '()']


def test_c6_r1():
    # [R1/normal] Grupos aninhados com múltiplos níveis internos
    r = separate_paren_groups('(()(()))')
    assert type(r).__name__ == 'list'
    assert r == ['(()(()))']


def test_c7_r1():
    # [R1/normal] Vários grupos simples consecutivos com espaços variados
    r = separate_paren_groups('()  ()   ()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()', '()']


def test_c8_r1():
    # [R1/normal] Grupo começando com espaços antes e depois do grupo
    r = separate_paren_groups('   (())   ')
    assert type(r).__name__ == 'list'
    assert r == ['(())']


def test_c9_r1():
    # [R1/normal] Espaços entre os parênteses de um mesmo grupo devem ser ignorados
    r = separate_paren_groups('( ( ) )')
    assert type(r).__name__ == 'list'
    assert r == ['(())']


def test_c10_r1():
    # [R1/normal] Grupos de mesmo formato repetidos
    r = separate_paren_groups('(()) (()) (())')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '(())', '(())']


def test_c11_r1():
    # [R1/fronteira] Entrada vazia: nenhum grupo deve ser retornado
    r = separate_paren_groups('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] Entrada composta apenas de espaços: nenhum grupo
    r = separate_paren_groups('     ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Grupos adjacentes sem espaço, onde o fechamento de um encosta na abertura do próximo
    r = separate_paren_groups('(())(())')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '(())']


def test_c15_r1():
    # [R1/fronteira] Grupo com profundidade de aninhamento máxima pequena (dois níveis) dentro de outro grupo com um nível
    r = separate_paren_groups('() (())')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())']


def test_c16_r1():
    # [R1/fronteira] Espaço apenas entre grupos, sem espaço dentro deles
    r = separate_paren_groups('(())()')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '()']


def test_c17_r1():
    # [R1/fronteira] Um grupo com um único par de espaços dentro dele é ainda um único grupo
    r = separate_paren_groups('( )')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c18_r1():
    # [R1/invalida] Grupo com parêntese de abertura sem fechamento correspondente (não balanceado)
    r = separate_paren_groups('(()')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/invalida] Parêntese de fechamento sem abertura correspondente (não balanceado)
    r = separate_paren_groups('())')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c20_r1():
    # [R1/invalida] Fechamento antes da abertura dentro de um grupo (ordem inválida)
    r = separate_paren_groups(')(')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/invalida] Grupos balanceados seguidos de um parêntese de abertura isolado no final
    r = separate_paren_groups('() (')
    assert type(r).__name__ == 'list'
    assert r == ['()']
