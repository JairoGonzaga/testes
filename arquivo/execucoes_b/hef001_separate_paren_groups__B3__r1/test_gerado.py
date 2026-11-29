"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring com três grupos de tamanhos e aninhamentos diferentes, com espaços entre eles
    r = separate_paren_groups('( ) (( )) (( )( ))')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo simples sem espaços
    r = separate_paren_groups('()')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c3_r1():
    # [R1/normal] Dois grupos simples colados sem espaços
    r = separate_paren_groups('()()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()']


def test_c4_r1():
    # [R1/normal] Um grupo com aninhamento de profundidade dois
    r = separate_paren_groups('(())')
    assert type(r).__name__ == 'list'
    assert r == ['(())']


def test_c5_r1():
    # [R1/normal] Grupo com aninhamento profundo de profundidade três
    r = separate_paren_groups('((()))')
    assert type(r).__name__ == 'list'
    assert r == ['((()))']


def test_c6_r1():
    # [R1/normal] Grupos separados por espaços múltiplos e sem espaços
    r = separate_paren_groups('(()())   ((())) ()')
    assert type(r).__name__ == 'list'
    assert r == ['(()())', '((()))', '()']


def test_c7_r1():
    # [R1/normal] Espaços no início e no fim da string devem ser ignorados
    r = separate_paren_groups('   () (())   ')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())']


def test_c8_r1():
    # [R1/normal] Grupo contendo espaços internos entre parênteses deve ter os espaços removidos
    r = separate_paren_groups('( ( ) )')
    assert type(r).__name__ == 'list'
    assert r == ['(())']


def test_c9_r1():
    # [R1/normal] Sequência de grupos independentes de tamanhos variados, sem espaços
    r = separate_paren_groups('()(())((()))')
    assert type(r).__name__ == 'list'
    assert r == ['()', '(())', '((()))']


def test_c10_r1():
    # [R1/normal] Grupo com dois filhos aninhados lado a lado dentro de um pai
    r = separate_paren_groups('(()())')
    assert type(r).__name__ == 'list'
    assert r == ['(()())']


def test_c11_r1():
    # [R1/fronteira] String vazia: não há grupos, deve retornar lista vazia
    r = separate_paren_groups('')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c12_r1():
    # [R1/fronteira] String apenas com espaços: sem grupos após ignorar espaços
    r = separate_paren_groups('     ')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c13_r1():
    # [R1/fronteira] Grupo mínimo de dois caracteres ao lado de outro grupo mínimo com espaço
    r = separate_paren_groups('() ()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()']


def test_c14_r1():
    # [R1/fronteira] Grupos que se tocam sem espaço entre eles, cada um balanceado
    r = separate_paren_groups('(())()')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '()']


def test_c15_r1():
    # [R1/fronteira] Grupo de aninhamento de profundidade um no limite inferior de um grupo maior
    r = separate_paren_groups('(()) ( )')
    assert type(r).__name__ == 'list'
    assert r == ['(())', '()']


def test_c16_r1():
    # [R1/fronteira] Um único par de parênteses com espaços ao redor de cada grupo
    r = separate_paren_groups(' ( ) ')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c17_r1():
    # [R1/invalida] Parêntese de abertura sem fechamento correspondente na string
    r = separate_paren_groups('(()')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c18_r1():
    # [R1/invalida] Parêntese de fechamento sem abertura correspondente
    r = separate_paren_groups('())')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c19_r1():
    # [R1/invalida] Parênteses que não se fecham na ordem correta, como ')('
    r = separate_paren_groups(')(')
    assert type(r).__name__ == 'list'
    assert r == []


def test_c20_r1():
    # [R1/invalida] Grupo balanceado seguido de um parêntese de abertura isolado no final
    r = separate_paren_groups('() (')
    assert type(r).__name__ == 'list'
    assert r == ['()']


def test_c21_r1():
    # [R1/normal] Grupo com aninhamento misto em duas partes separadas por espaço
    r = separate_paren_groups('((())) (()())')
    assert type(r).__name__ == 'list'
    assert r == ['((()))', '(()())']


def test_c22_r1():
    # [R1/normal] Vários grupos simples separados por espaços
    r = separate_paren_groups('() () () ()')
    assert type(r).__name__ == 'list'
    assert r == ['()', '()', '()', '()']


def test_c23_r1():
    # [R1/fronteira] Grupo de profundidade máxima pequena seguido de grupo simples sem espaço
    r = separate_paren_groups('((()))()')
    assert type(r).__name__ == 'list'
    assert r == ['((()))', '()']


def test_c24_r1():
    # [R1/invalida] Grupo aninhado com fechamento a menos no meio da string
    r = separate_paren_groups('(()) ((())')
    assert type(r).__name__ == 'list'
    assert r == ['(())']
