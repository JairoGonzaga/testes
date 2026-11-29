"""Testes gerados pela condição B (agente) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: múltiplos grupos separados por espaços são separados corretamente e espaços são ignorados
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo balanceado sem espaços é devolvido como uma lista com um elemento
    assert separate_paren_groups('(())') == ['(())']


def test_c3_r1():
    # [R1/normal] Grupos com parênteses aninhados profundamente são preservados como um único grupo
    assert separate_paren_groups('((()))') == ['((()))']


def test_c4_r1():
    # [R1/normal] Grupos balanceados consecutivos sem espaços são separados em strings distintas
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_c5_r1():
    # [R1/normal] Espaços em excesso (início, fim e entre parênteses de um mesmo grupo) são ignorados e não aparecem no resultado
    assert separate_paren_groups('  ( ( ) )   ') == ['(())']


def test_c6_r1():
    # [R1/fronteira] String vazia não contém grupos, resultando em lista vazia
    assert separate_paren_groups('') == []


def test_c7_r1():
    # [R1/fronteira] String composta apenas por espaços não contém grupos, resultando em lista vazia
    assert separate_paren_groups('     ') == []


def test_c8_r1():
    # [R1/fronteira] Par de parênteses mínimo, sem espaços, é um grupo válido
    assert separate_paren_groups('()') == ['()']


def test_c9_r1():
    # [R1/normal] Grupos com aninhamento misto (um grupo que contém outro e um grupo irmão) são separados sem quebrar a estrutura interna
    assert separate_paren_groups('(()()) ((()))') == ['(()())', '((()))']
