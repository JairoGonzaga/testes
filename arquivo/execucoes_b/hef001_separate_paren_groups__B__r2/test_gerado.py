"""Testes gerados pela condição B (agente) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: múltiplos grupos separados por espaços são separados e espaços são ignorados
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo balanceado sem espaços é devolvido como lista com um elemento
    assert separate_paren_groups('(())') == ['(())']


def test_c3_r1():
    # [R1/normal] Grupos sem espaços entre eles devem ser separados corretamente
    assert separate_paren_groups('()()') == ['()', '()']


def test_c4_r1():
    # [R1/normal] Grupos aninhados dentro de um mesmo grupo permanecem juntos no mesmo elemento
    assert separate_paren_groups('((()))()') == ['((()))', '()']


def test_c5_r1():
    # [R1/normal] Espaços em excesso (inicio, fim e entre parênteses de um mesmo grupo) são ignorados
    assert separate_paren_groups('  ( ( ) )   ') == ['(())']


def test_c6_r1():
    # [R1/normal] Grupos de tamanhos diferentes são todos separados e preservados na ordem de aparição
    assert separate_paren_groups('() (()) ((()))') == ['()', '(())', '((()))']


def test_c7_r1():
    # [R1/fronteira] String vazia não contém grupos, resultando em lista vazia
    assert separate_paren_groups('') == []


def test_c8_r1():
    # [R1/fronteira] String composta apenas por espaços não contém grupos, resultando em lista vazia
    assert separate_paren_groups('     ') == []


def test_c9_r1():
    # [R1/fronteira] Menor grupo possível: par de parênteses vazio
    assert separate_paren_groups('()') == ['()']


def test_c10_r1():
    # [R1/fronteira] Grupo com um espaço entre o parêntese de abertura e fechamento é tratado como '()'
    assert separate_paren_groups('( )') == ['()']
