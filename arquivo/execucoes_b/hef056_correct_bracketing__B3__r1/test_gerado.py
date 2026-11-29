"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único colchete de abertura sem fechamento retorna False (exemplo da docstring)
    r = correct_bracketing('<')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Par simples de abertura e fechamento retorna True (exemplo da docstring)
    r = correct_bracketing('<>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Pares aninhados e sequenciais balanceados retornam True (exemplo da docstring)
    r = correct_bracketing('<<><>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Fechamento antes de abertura torna a sequência inválida mesmo com quantidades iguais (exemplo da docstring)
    r = correct_bracketing('><<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui colchetes, logo cada abertura tem fechamento correspondente (vacuamente verdadeiro)
    r = correct_bracketing('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Apenas um colchete de fechamento não possui abertura correspondente
    r = correct_bracketing('>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Dois colchetes de abertura sem nenhum fechamento retornam False
    r = correct_bracketing('<<')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Dois fechamentos sem nenhuma abertura retornam False
    r = correct_bracketing('>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Par aninhado mínimo '<<>>' é balanceado e retorna True
    r = correct_bracketing('<<>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/fronteira] Fechamento seguido de abertura no início invalida a sequência mesmo com dois pares totais
    r = correct_bracketing('><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Abertura sobrando após um par completo retorna False
    r = correct_bracketing('<><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Fechamento extra ao final após pares balanceados retorna False
    r = correct_bracketing('<>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Três pares sequenciais retornam True
    r = correct_bracketing('<><><>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c14_r1():
    # [R1/normal] Aninhamento profundo de três níveis retorna True
    r = correct_bracketing('<<<>>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/normal] Fechamento intercalado antes da abertura correspondente retorna False
    r = correct_bracketing('<><>><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/normal] Caso com abertura não fechada no meio de sequência válida retorna False
    r = correct_bracketing('<<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Par interno inválido invalida o conjunto externo mesmo com contagens iguais
    r = correct_bracketing('<><<>>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/normal] Sequência longa e balanceada de pares alternados retorna True
    r = correct_bracketing('<<>><<>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/normal] Abertura não fechada após vários pares válidos retorna False
    r = correct_bracketing('<><><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c21_r1():
    # [R1/invalida] Caractere fora do alfabeto '<' e '>' não é coberto pelas regras; entrada mantida fora do domínio sem expectativa definida
    r = correct_bracketing('<a>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] Par de fechamento precedido de abertura não correspondente em posição interna retorna False
    r = correct_bracketing('<<><')
    assert type(r).__name__ == 'bool'
    assert r == False
