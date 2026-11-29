"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef061_correct_bracketing."""

import math

import pytest

from alvo import correct_bracketing


def test_c1_r1():
    # [R1/normal] Um único parêntese de abertura sem fechamento deve ser inválido
    r = correct_bracketing('(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c2_r1():
    # [R1/normal] Par simples de parênteses balanceado
    r = correct_bracketing('()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c3_r1():
    # [R1/normal] Parênteses aninhados e balanceados
    r = correct_bracketing('(()())')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] Fechamento antes da abertura torna a sequência inválida
    r = correct_bracketing(')(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] Exemplo da docstring com fechamento inicial e abertura sem fechamento final
    r = correct_bracketing(')(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/fronteira] String vazia: nenhum parêntese, nenhuma abertura pendente, deve ser balanceada
    r = correct_bracketing('')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/fronteira] Apenas um parêntese de fechamento
    r = correct_bracketing(')')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c8_r1():
    # [R1/fronteira] Dois parênteses de abertura seguidos sem fechamento
    r = correct_bracketing('((')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c9_r1():
    # [R1/fronteira] Dois parênteses de fechamento seguidos sem abertura
    r = correct_bracketing('))')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/fronteira] Par balanceado seguido de fechamento extra
    r = correct_bracketing('())')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c11_r1():
    # [R1/fronteira] Par balanceado precedido de abertura extra
    r = correct_bracketing('(()')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/fronteira] Dois pares balanceados em sequência
    r = correct_bracketing('()()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c13_r1():
    # [R1/fronteira] Aninhamento profundo balanceado com três níveis
    r = correct_bracketing('((()))')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] Parênteses balanceados com um fechamento antes da abertura correspondente no meio
    r = correct_bracketing('())(')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] Par interno vazio dentro de par externo balanceado
    r = correct_bracketing('(())')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c17_r1():
    # [R1/fronteira] Três aberturas e três fechamentos intercalados de forma válida
    r = correct_bracketing('()()()')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c18_r1():
    # [R1/fronteira] Sequência com quantidades iguais de abertura e fechamento mas ordem inválida no fim
    r = correct_bracketing('()))((')
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/invalida] Caractere que não é parêntese deve ser tratado como entrada fora do domínio das regras
    r = correct_bracketing('(a)')
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c20_r1():
    # [R1/invalida] Entrada com espaço no meio, fora do alfabeto de parênteses
    r = correct_bracketing('( )')
    assert type(r).__name__ == 'bool'
    assert r == True
