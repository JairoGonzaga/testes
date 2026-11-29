"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef052_below_threshold."""

import math

import pytest

from alvo import below_threshold


def test_c1_r1():
    # [R1/normal] todos os elementos abaixo do limite (exemplo da docstring)
    r = below_threshold([1, 2, 4, 10], 100)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c2_r1():
    # [R1/normal] um elemento acima do limite (exemplo da docstring)
    r = below_threshold([1, 20, 4, 10], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c3_r1():
    # [R1/normal] lista com um único elemento abaixo do limite
    r = below_threshold([3], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c4_r1():
    # [R1/normal] lista com um único elemento acima do limite
    r = below_threshold([7], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c5_r1():
    # [R1/normal] todos os elementos acima do limite
    r = below_threshold([10, 20, 30], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c6_r1():
    # [R1/normal] elementos negativos todos abaixo do limite
    r = below_threshold([-5, -3, -1], 0)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c7_r1():
    # [R1/normal] mistura de negativos e positivos, todos abaixo do limite
    r = below_threshold([-4, 2, -1, 3], 4)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c8_r1():
    # [R1/normal] limite negativo com elementos abaixo
    r = below_threshold([-10, -8, -9], -5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c9_r1():
    # [R1/normal] limite negativo com um elemento acima
    r = below_threshold([-10, -2, -9], -5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c10_r1():
    # [R1/normal] elementos repetidos todos abaixo do limite
    r = below_threshold([2, 2, 2, 2], 3)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c11_r1():
    # [R1/normal] último elemento acima do limite, demais abaixo
    r = below_threshold([1, 2, 3, 9], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c12_r1():
    # [R1/normal] primeiro elemento acima do limite, demais abaixo
    r = below_threshold([9, 1, 2, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c13_r1():
    # [R1/fronteira] elemento igual ao limite (não é estritamente abaixo)
    r = below_threshold([1, 5, 3], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c14_r1():
    # [R1/fronteira] elemento um unidade abaixo do limite
    r = below_threshold([4], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c15_r1():
    # [R1/fronteira] elemento um unidade acima do limite
    r = below_threshold([6], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c16_r1():
    # [R1/fronteira] todos os elementos iguais ao limite
    r = below_threshold([5, 5, 5], 5)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c17_r1():
    # [R1/fronteira] limite zero com elemento zero
    r = below_threshold([0], 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c18_r1():
    # [R1/fronteira] limite zero com elemento -1 (abaixo) e 0 (igual)
    r = below_threshold([-1, 0], 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c19_r1():
    # [R1/fronteira] limite zero com elemento 1 (acima)
    r = below_threshold([1, -2], 0)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c20_r1():
    # [R1/invalida] lista vazia (regra não define resultado explícito; entrada de borda)
    r = below_threshold([], 5)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c21_r1():
    # [R1/normal] lista longa com todos abaixo do limite
    r = below_threshold([1, 2, 3, 4, 5, 6, 7, 8, 9], 10)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c22_r1():
    # [R1/normal] lista longa com um elemento acima no meio
    r = below_threshold([1, 2, 3, 4, 50, 6, 7, 8], 10)
    assert type(r).__name__ == 'bool'
    assert r == False


def test_c23_r1():
    # [R1/normal] limite alto com elementos abaixo
    r = below_threshold([100, 200, 50], 1000)
    assert type(r).__name__ == 'bool'
    assert r == True


def test_c24_r1():
    # [R1/normal] argumentos passados como kwargs
    r = below_threshold(l=[1, 2, 3], t=4)
    assert type(r).__name__ == 'bool'
    assert r == True
