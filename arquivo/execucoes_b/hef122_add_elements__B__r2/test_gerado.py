"""Testes gerados pela condição B (agente) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma dos elementos de até dois dígitos nos primeiros k=4 elementos (21 + 3 = 24; 111 e 4000 são excluídos)
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos dos primeiros k têm no máximo dois dígitos; soma simples
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_c3_r1():
    # [R1/normal] Nenhum dos primeiros k elementos tem até dois dígitos; o retorno deve ser 0
    assert add_elements([100, 200, 300, 4], 3) == 0


def test_c4_r1():
    # [R1/fronteira] Elemento com exatamente dois dígitos (99) é incluído; com três dígitos (100) é excluído
    assert add_elements([99, 100], 2) == 99


def test_c5_r1():
    # [R1/fronteira] Elemento de um dígito no limite inferior de módulo (0) é incluído na soma
    assert add_elements([0, 111], 2) == 0


def test_c6_r1():
    # [R1/fronteira] Número negativo com até dois dígitos (-99) é incluído na soma
    assert add_elements([-99, 5, 1000], 2) == -94


def test_c7_r1():
    # [R1/fronteira] Número negativo com três dígitos (-100) é excluído
    assert add_elements([-100, 7], 2) == 7


def test_c8_r1():
    # [R1/fronteira] Apenas o primeiro elemento é considerado quando k=1
    assert add_elements([5, 6, 7], 1) == 5


def test_c9_r1():
    # [R1/fronteira] Com k igual a len(arr), todos os elementos são considerados
    assert add_elements([1, 22, 333], 3) == 23


def test_c10_r1():
    # [R1/fronteira] Elementos além da posição k não entram na soma mesmo que tenham até dois dígitos
    assert add_elements([1, 2, 3, 4, 5, 6], 2) == 3


def test_c11_r1():
    # [R1/normal] Arrays de tamanho 1 no limite mínimo de len(arr) com k=1 e elemento de dois dígitos
    assert add_elements([42], 1) == 42


def test_c12_r1():
    # [R1/fronteira] Array de tamanho máximo (100) com k=100 onde todos os elementos têm até dois dígitos
    assert add_elements([1]*100, 100) == 100
