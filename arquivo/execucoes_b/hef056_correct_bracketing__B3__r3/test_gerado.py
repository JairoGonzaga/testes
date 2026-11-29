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
    # [R1/normal] Fechamento antes da abertura correspondente retorna False (exemplo da docstring)
    r = correct_bracketing('><<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/fronteira] String vazia não possui colchetes; cada abertura tem fechamento correspondente (vacuamente verdadeiro)
    r = correct_bracketing('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c6_r1():
    # [R1/fronteira] Único colchete de fechamento não tem abertura correspondente
    r = correct_bracketing('>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c7_r1():
    # [R1/normal] Duas aberturas sem nenhum fechamento retornam False
    r = correct_bracketing('<<')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] Dois fechamentos sem nenhuma abertura retornam False
    r = correct_bracketing('>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/normal] Duas aberturas seguidas de dois fechamentos balanceiam aninhamento e retornam True
    r = correct_bracketing('<<>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] Dois pares sequenciais independentes retornam True
    r = correct_bracketing('<><>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] Par seguido de fechamento extra retorna False
    r = correct_bracketing('<>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] Abertura extra após par balanceado retorna False
    r = correct_bracketing('<><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/normal] Três aberturas com um fechamento deixam abertura pendente e retornam False
    r = correct_bracketing('<<<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/normal] Três pares aninhados balanceados retornam True
    r = correct_bracketing('<<<>>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Fechamento inicial sem abertura prévia torna a string inválida mesmo que haja pares depois
    r = correct_bracketing('><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Par que começa com fechamento inverte a ordem e retorna False
    r = correct_bracketing('>><<')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/normal] Sequência com par interno balanceado dentro de par externo retorna True
    r = correct_bracketing('<<>><>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/normal] Sequência longa e balanceada de pares sequenciais retorna True
    r = correct_bracketing('<><><><>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c19_r1():
    # [R1/normal] Fechamento intercalado com aberturas não balanceadas retorna False
    r = correct_bracketing('<><><>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] Caractere fora do alfabeto '<' e '>' presente; o comportamento não é definido pelas regras
    r = correct_bracketing('<a>')
    assert type(r).__name__ == 'bool'
    assert r == True
