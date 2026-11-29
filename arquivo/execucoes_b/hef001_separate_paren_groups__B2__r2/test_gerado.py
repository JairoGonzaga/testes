"""Testes gerados pela condição B2 (agente v2) para hef001_separate_paren_groups."""

import math

import pytest

from alvo import separate_paren_groups


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: três grupos balanceados separados por espaços são devolvidos como strings individuais, sem espaços
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']


def test_c2_r1():
    # [R1/normal] Um único grupo simples sem espaços retorna uma lista com esse grupo
    assert separate_paren_groups('()') == ['()']


def test_c3_r1():
    # [R1/normal] Grupos sem nenhum espaço entre eles são separados corretamente
    assert separate_paren_groups('()()()') == ['()', '()', '()']


def test_c4_r1():
    # [R1/normal] Grupo com aninhamento profundo é preservado inteiro como um único grupo
    assert separate_paren_groups('((()))') == ['((()))']


def test_c5_r1():
    # [R1/normal] Grupos com aninhamento misto são separados sem alterar sua estrutura interna
    assert separate_paren_groups('(()()) ((())) ()') == ['(()())', '((()))', '()']


def test_c6_r1():
    # [R1/normal] Múltiplos espaços consecutivos entre grupos são ignorados
    assert separate_paren_groups('()    (())') == ['()', '(())']


def test_c7_r1():
    # [R1/normal] Espaços no início e no fim da entrada são ignorados
    assert separate_paren_groups('   ( )   ') == ['()']


def test_c8_r1():
    # [R1/normal] Espaços no meio de um grupo são removidos e o grupo resultante é balanceado
    assert separate_paren_groups('( ( ) )') == ['(())']


def test_c9_r1():
    # [R1/normal] Caracteres de tabulação e quebra de linha, tratados como espaços, não aparecem no resultado
    assert separate_paren_groups('(\t)\n(())') == ['()', '(())']


def test_c10_r1():
    # [R1/normal] Vários grupos com estruturas diferentes são todos separados na ordem de aparição
    assert separate_paren_groups('(()) () ((())) (()()())') == ['(())', '()', '((()))', '(()()())']


def test_c11_r1():
    # [R1/fronteira] Entrada vazia não contém grupos e deve devolver lista vazia
    assert separate_paren_groups('') == []


def test_c12_r1():
    # [R1/fronteira] Entrada composta apenas por espaços não contém grupos e deve devolver lista vazia
    assert separate_paren_groups('     ') == []


def test_c13_r1():
    # [R1/fronteira] Par de parênteses mais simples possível é um grupo válido
    assert separate_paren_groups('()') == ['()']


def test_c14_r1():
    # [R1/fronteira] Dois grupos mínimos adjacentes com um espaço entre eles são separados
    assert separate_paren_groups('() ()') == ['()', '()']


def test_c15_r1():
    # [R1/fronteira] Grupo com um nível de aninhamento além do mínimo é separado corretamente
    assert separate_paren_groups('(()) ()') == ['(())', '()']


def test_c16_r1():
    # [R1/normal] Grupos aninhados dentro de outro grupo não são separados como grupos independentes
    assert separate_paren_groups('(()()) ()') == ['(()())', '()']


def test_c17_r1():
    # [R1/normal] Grupo longo com vários subgrupos internos é devolvido inteiro
    assert separate_paren_groups('(()()()()) ()') == ['(()()()())', '()']


def test_c18_r1():
    # [R1/normal] Dois grupos idênticos separados por espaço são devolvidos como duas strings iguais
    assert separate_paren_groups('(()) (())') == ['(())', '(())']


def test_c19_r1():
    # [R1/normal] Grupos com espaços entre parênteses de abertura e fechamento são normalizados sem espaços
    assert separate_paren_groups('( ( ) ( ) )  ( )') == ['(()())', '()']


def test_c20_r1():
    # [R1/normal] Entrada com muitos grupos simples pequenos retorna todos na ordem correta
    assert separate_paren_groups('() () () () ()') == ['()', '()', '()', '()', '()']


def test_c21_r1():
    # [R1/normal] Retorno é uma lista de strings, não uma tupla ou outro tipo
    assert separate_paren_groups('(()) ()') == ['(())', '()']
