"""Testes gerados pela condição B2 (agente v2) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: três grupos balanceados separados por espaços são devolvidos como strings sem espaços
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo simples sem espaços
    assert separate_paren_groups('()') == ['()']


def test_c3_r1():
    # [R1/normal] Dois grupos simples consecutivos sem espaços entre eles
    assert separate_paren_groups('()()') == ['()', '()']


def test_c4_r1():
    # [R1/normal] Grupo com aninhamento profundo de três níveis
    assert separate_paren_groups('((()))') == ['((()))']


def test_c5_r1():
    # [R1/normal] Grupo aninhado seguido de grupo simples, com espaços
    assert separate_paren_groups('(()) ()') == ['(())', '()']


def test_c6_r1():
    # [R1/normal] Grupo simples seguido de grupo aninhado, com espaços
    assert separate_paren_groups('() (())') == ['()', '(())']


def test_c7_r1():
    # [R1/normal] Grupos com espaços internos a cada grupo; os espaços devem ser ignorados
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_c8_r1():
    # [R1/normal] Vários espaços consecutivos entre grupos devem ser tratados como separadores ignorados
    assert separate_paren_groups('()    (())') == ['()', '(())']


def test_c9_r1():
    # [R1/normal] Espaços no início e no fim da string são ignorados
    assert separate_paren_groups('   () (())   ') == ['()', '(())']


def test_c10_r1():
    # [R1/normal] Quatro grupos balanceados separados entre si
    assert separate_paren_groups('() (()) ((())) (())()') == ['()', '(())', '((()))', '(())()']


def test_c11_r1():
    # [R1/normal] Grupo com dois filhos aninhados, formando estrutura mista
    assert separate_paren_groups('(()())') == ['(()())']


def test_c12_r1():
    # [R1/normal] Grupos aninhados sequenciais em diferentes profundidades
    assert separate_paren_groups('(()()) ((())) ()') == ['(()())', '((()))', '()']


def test_c13_r1():
    # [R1/fronteira] String vazia não contém grupos e deve resultar em lista vazia
    assert separate_paren_groups('') == []


def test_c14_r1():
    # [R1/fronteira] String composta apenas por espaços não contém grupos, resultando em lista vazia
    assert separate_paren_groups('     ') == []


def test_c15_r1():
    # [R1/fronteira] Grupo de tamanho mínimo: par de parênteses sem nada dentro, sem espaços ao redor
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_c16_r1():
    # [R1/fronteira] Grupo mínimo com espaço entre os parênteses; o espaço é ignorado e o grupo resulta em '()'
    assert separate_paren_groups('( )') == ['()']


def test_c17_r1():
    # [R1/fronteira] Fronteira de separação: grupo que termina imediatamente antes do início do próximo, sem espaço
    assert separate_paren_groups('(())()') == ['(())', '()']


def test_c18_r1():
    # [R1/fronteira] Entrada de um único par com espaço apenas à direita
    assert separate_paren_groups('() ') == ['()']


def test_c19_r1():
    # [R1/normal] Grupo com muitos níveis de aninhamento sem separação entre grupos
    assert separate_paren_groups('(((())))') == ['(((())))']


def test_c20_r1():
    # [R1/normal] Muitos grupos simples em sequência com espaços irregulares
    assert separate_paren_groups('()  ()   ()    ()') == ['()', '()', '()', '()']
