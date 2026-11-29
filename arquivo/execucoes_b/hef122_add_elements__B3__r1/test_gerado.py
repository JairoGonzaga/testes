"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos elementos de até dois dígitos nos k primeiros
    r = add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4)
    assert type(r).__name__ == 'int'
    assert r == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos têm até dois dígitos
    r = add_elements([1, 2, 3, 4], 4)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c3_r1():
    # [R1/normal] Nenhum elemento nos k primeiros tem até dois dígitos
    r = add_elements([100, 200, 300], 3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c4_r1():
    # [R1/normal] Mistura de elementos com e sem dois dígitos
    r = add_elements([5, 150, 12, 1000], 4)
    assert type(r).__name__ == 'int'
    assert r == 17


def test_c5_r1():
    # [R1/normal] Somente os k primeiros elementos são considerados; elementos após k são ignorados
    r = add_elements([1, 2, 3, 4, 5], 2)
    assert type(r).__name__ == 'int'
    assert r == 3


def test_c6_r1():
    # [R1/normal] Números negativos com até dois dígitos (ex.: -9 e -10) devem contar
    r = add_elements([-9, -10, -100, 5], 4)
    assert type(r).__name__ == 'int'
    assert r == -14


def test_c7_r1():
    # [R1/normal] Zero é elemento com um dígito
    r = add_elements([0, 0, 0], 3)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c8_r1():
    # [R1/normal] Números com três dígitos nos k primeiros não entram na soma
    r = add_elements([99, 100, 50], 3)
    assert type(r).__name__ == 'int'
    assert r == 149


def test_c9_r1():
    # [R1/normal] Lista com um único elemento de dois dígitos
    r = add_elements([42], 1)
    assert type(r).__name__ == 'int'
    assert r == 42


def test_c10_r1():
    # [R1/normal] Lista com um único elemento de três dígitos
    r = add_elements([123], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c11_r1():
    # [R1/normal] Negativo de três dígitos (-100) não conta como até dois dígitos
    r = add_elements([-100, 7], 2)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c12_r1():
    # [R1/normal] Repetição de valores com dois dígitos é somada a cada ocorrência
    r = add_elements([11, 11, 11], 3)
    assert type(r).__name__ == 'int'
    assert r == 33


def test_c13_r1():
    # [R1/fronteira] Limite inferior de k: k = 1 considera somente o primeiro elemento
    r = add_elements([10, 20, 30], 1)
    assert type(r).__name__ == 'int'
    assert r == 10


def test_c14_r1():
    # [R1/fronteira] k = 1 com primeiro elemento de três dígitos resulta em soma zero
    r = add_elements([500, 10, 20], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c15_r1():
    # [R1/fronteira] k igual a len(arr): todos os elementos são considerados
    r = add_elements([1, 22, 333], 3)
    assert type(r).__name__ == 'int'
    assert r == 23


def test_c16_r1():
    # [R1/fronteira] Limite superior de dígitos: 99 entra, 100 não entra (k = len(arr))
    r = add_elements([99, 100], 2)
    assert type(r).__name__ == 'int'
    assert r == 99


def test_c17_r1():
    # [R1/fronteira] Limite inferior de dígitos: 10 entra (dois dígitos), 9 entra (um dígito)
    r = add_elements([9, 10], 2)
    assert type(r).__name__ == 'int'
    assert r == 19


def test_c18_r1():
    # [R1/fronteira] Tamanho mínimo de arr (1 elemento) com k = 1
    r = add_elements([7], 1)
    assert type(r).__name__ == 'int'
    assert r == 7


def test_c19_r1():
    # [R1/fronteira] k = len(arr) com lista de tamanho 2 e apenas um elemento válido
    r = add_elements([1000, 5], 2)
    assert type(r).__name__ == 'int'
    assert r == 5


def test_c20_r1():
    # [R1/fronteira] Valor -99 (limite negativo de dois dígitos) entra na soma
    r = add_elements([-99, -100], 2)
    assert type(r).__name__ == 'int'
    assert r == -99


def test_c21_r1():
    # [R1/invalida] k igual a zero está fora da restrição 1 <= k
    r = add_elements([1, 2, 3], 0)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c22_r1():
    # [R1/invalida] k maior que len(arr) está fora da restrição k <= len(arr)
    r = add_elements([1, 2, 3], 4)
    assert type(r).__name__ == 'int'
    assert r == 6


def test_c23_r1():
    # [R1/invalida] Lista vazia está fora da restrição 1 <= len(arr)
    r = add_elements([], 1)
    assert type(r).__name__ == 'int'
    assert r == 0


def test_c24_r1():
    # [R1/invalida] k negativo está fora da restrição 1 <= k
    r = add_elements([1, 2, 3], -1)
    assert type(r).__name__ == 'int'
    assert r == 3
