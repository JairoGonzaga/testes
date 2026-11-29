"""Testes gerados pela condição B (agente) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: múltiplos grupos separados por espaços são separados corretamente e os espaços são ignorados
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Grupo único sem espaços é devolvido como lista com um elemento
    assert separate_paren_groups('(())') == ['(())']


def test_c3_r1():
    # [R1/normal] Grupos separados sem espaços entre eles (ex.: '()()') devem ser separados em grupos individuais
    assert separate_paren_groups('()()') == ['()', '()']


def test_c4_r1():
    # [R1/normal] Espaços em excesso, inclusive no início e no fim, são ignorados
    assert separate_paren_groups('   ( )   (( ))  ') == ['()', '(())']


def test_c5_r1():
    # [R1/normal] Grupos aninhados não são separados: o grupo externo inteiro é um único elemento
    assert separate_paren_groups('((()))') == ['((()))']


def test_c6_r1():
    # [R1/normal] Vários grupos aninhados de profundidades diferentes são separados cada um como um grupo completo
    assert separate_paren_groups('(()()) ((())) () ((())()())') == ['(()())', '((()))', '()', '((())()())']


def test_c7_r1():
    # [R1/fronteira] String vazia não contém grupos e deve resultar em lista vazia
    assert separate_paren_groups('') == []


def test_c8_r1():
    # [R1/fronteira] String composta apenas por espaços não contém grupos e deve resultar em lista vazia
    assert separate_paren_groups('     ') == []


def test_c9_r1():
    # [R1/fronteira] Menor grupo balanceado possível, um par de parênteses
    assert separate_paren_groups('()') == ['()']


def test_c10_r1():
    # [R1/fronteira] Vários pares mínimos separados por espaços
    assert separate_paren_groups('() () ()') == ['()', '()', '()']
