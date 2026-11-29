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
    # [R1/normal] Um único grupo simples de parênteses
    r = separate_paren_groups('()')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c3_r1():
    # [R1/normal] Dois grupos simples sem espaços entre eles
    r = separate_paren_groups('()()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()']


def test_c4_r1():
    # [R1/normal] Grupo com aninhamento de profundidade dois
    r = separate_paren_groups('(())')
    assert type(r).__name__ == 'list'
    assert r == ['(())']


def test_c5_r1():
    # [R1/normal] Grupo com aninhamento de profundidade três
    r = separate_paren_groups('((()))')
    assert type(r).__name__ == 'list'
    assert r == ['((()))']


def test_c6_r1():
    # [R1/normal] Grupo com dois filhos aninhados internos
    r = separate_paren_groups('(()())')
    assert type(r).__name__ == 'list'
    assert r == ['(()())']


def test_c7_r1():
    # [R1/normal] Vários grupos separados por espaços variados (espaços múltiplos e ausentes)
    r = separate_paren_groups('(())  ()  (()) ()')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '()', '(())', '()']


def test_c8_r1():
    # [R1/normal] Espaços no início e no fim da string devem ser ignorados
    r = separate_paren_groups('   () (())   ')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())']


def test_c9_r1():
    # [R1/normal] Grupos com espaços no interior dos parênteses devem ter os espaços removidos
    r = separate_paren_groups('( ( ) )')
    assert type(r).__name__ == 'list'
    assert r == ['(())']


def test_c10_r1():
    # [R1/normal] Vários grupos de mesmo formato em sequência
    r = separate_paren_groups('() () ()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()', '()']


def test_c11_r1():
    # [R1/normal] Grupo profundamente aninhado seguido de grupo simples
    r = separate_paren_groups('(((())))()')
    assert type(r).__name__ == 'list'
    assert r == ['(((())))', '()']


def test_c12_r1():
    # [R1/fronteira] String vazia: nenhum grupo deve resultar em lista vazia
    r = separate_paren_groups('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] String composta apenas por espaços: equivale a vazia após ignorar espaços
    r = separate_paren_groups('     ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c14_r1():
    # [R1/fronteira] Grupos adjacentes sem espaço que formam um grupo balanceado nested vs. dois grupos: '(())' deve ser um único grupo
    r = separate_paren_groups('(()) ()')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '()']


def test_c16_r1():
    # [R1/fronteira] Grupo com profundidade exatamente dois seguido de grupo simples, testando separação na fronteira do fechamento
    r = separate_paren_groups('(()) (())')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '(())']


def test_c17_r1():
    # [R1/fronteira] Grupos justapostos sem espaço: '()()' deve gerar dois grupos, não um
    r = separate_paren_groups('()(())')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())']


def test_c18_r1():
    # [R1/invalida] Parêntese de abertura sem fechamento: grupo não balanceado
    r = separate_paren_groups('(()')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c19_r1():
    # [R1/invalida] Parêntese de fechamento sem abertura correspondente
    r = separate_paren_groups('())(')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c20_r1():
    # [R1/invalida] Apenas um parêntese de abertura
    r = separate_paren_groups('(')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c21_r1():
    # [R1/invalida] Apenas um parêntese de fechamento
    r = separate_paren_groups(')')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c22_r1():
    # [R1/invalida] Grupos que não são balanceados mesmo com espaços entre eles
    r = separate_paren_groups('( ) ( ))')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()']
