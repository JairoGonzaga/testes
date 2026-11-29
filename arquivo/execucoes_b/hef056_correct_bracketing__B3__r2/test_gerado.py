"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef056_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] string vazia não tem brackets abertos nem fechados, deve ser balanceada
    r = correct_bracketing('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] um único bracket de abertura sem fechamento (exemplo da docstring)
    r = correct_bracketing('<')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] um único bracket de fechamento sem abertura
    r = correct_bracketing('>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c4_r1():
    # [R1/normal] par simples correto (exemplo da docstring)
    r = correct_bracketing('<>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c5_r1():
    # [R1/normal] fechamento antes da abertura, mesmo com a contagem igual (exemplo da docstring)
    r = correct_bracketing('><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] pares aninhados e sequenciais balanceados (exemplo da docstring)
    r = correct_bracketing('<<><>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] fechamento inicial inválido seguido de pares válidos (exemplo da docstring)
    r = correct_bracketing('><<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/normal] dois pares sequenciais simples
    r = correct_bracketing('<><>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] dois pares aninhados simples
    r = correct_bracketing('<<>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c10_r1():
    # [R1/normal] aberturas em excesso no fim, com mesma quantidade de fechamentos total
    r = correct_bracketing('<>><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/normal] duas aberturas seguidas sem fechamento suficiente
    r = correct_bracketing('<<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] dois fechamentos seguidos sem abertura correspondente
    r = correct_bracketing('>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] contagens iguais de abertura e fechamento mas ordem inválida no início
    r = correct_bracketing('><><')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] uma abertura a mais que fechamentos, no final de uma sequência balanceada
    r = correct_bracketing('<<>><<>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] uma abertura a menos, imediatamente após um par balanceado
    r = correct_bracketing('<><>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] caractere fora do conjunto '<' e '>' dentro da string; regras não definem o resultado, então entrada inválida apenas ilustrativa
    r = correct_bracketing('<a>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] padrão profundo balanceado com vários níveis de aninhamento
    r = correct_bracketing('<<<>>>')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] padrão profundo com um fechamento a menos no meio
    r = correct_bracketing('<<<>>')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] sequência de pares alternados balanceada
    r = correct_bracketing('<><><>')
    assert type(r).__name__ == 'bool'
    assert r == True
