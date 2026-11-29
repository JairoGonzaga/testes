"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5 (área 6.00)
    r = triangle_area(3, 4, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Triângulo equilátero de lado 2
    r = triangle_area(2, 2, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.73, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Triângulo isósceles válido
    r = triangle_area(5, 5, 6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(12.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Triângulo escaleno válido com lados não inteiros
    r = triangle_area(2.5, 3.5, 4.0)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(4.33, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Ordem dos lados não deve alterar o resultado (maior primeiro)
    r = triangle_area(5, 4, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Ordem dos lados com o maior no meio
    r = triangle_area(4, 5, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Triângulo válido com lados pequenos e área com arredondamento para 2 casas
    r = triangle_area(1, 1, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.43, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/normal] Triângulo válido de lados grandes
    r = triangle_area(30, 40, 50)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(600.0, rel=1e-06, abs=1e-06)


def test_c9_r1():
    # [R1/fronteira] Soma de dois lados um pouco maior que o terceiro (válido, quase degenerado)
    r = triangle_area(1, 2, 2.9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.52, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro: degenerado, não é triângulo válido
    r = triangle_area(1, 2, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c11_r1():
    # [R1/fronteira] Soma de dois lados um pouco menor que o terceiro (inválido)
    r = triangle_area(1, 2, 3.1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c12_r1():
    # [R1/fronteira] Lado nulo: soma de dois lados não supera o terceiro (inválido)
    r = triangle_area(0, 3, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c13_r1():
    # [R1/fronteira] Lado pequeno positivo com outros dois iguais (válido)
    r = triangle_area(0.1, 1, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.05, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/invalida] Um lado muito maior que a soma dos outros dois (exemplo da docstring)
    r = triangle_area(1, 2, 10)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/invalida] Lados que não formam triângulo: 1, 1, 3
    r = triangle_area(1, 1, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c16_r1():
    # [R1/invalida] Lado negativo torna a configuração inválida
    r = triangle_area(-3, 4, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/invalida] Todos os lados negativos
    r = triangle_area(-1, -1, -1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/invalida] Todos os lados zero
    r = triangle_area(0, 0, 0)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/invalida] Dois lados zero e um positivo
    r = triangle_area(0, 0, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/invalida] Lados muito desiguais com um negativo
    r = triangle_area(10, -2, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/invalida] Lado do meio grande demais (1, 10, 2)
    r = triangle_area(1, 10, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c22_r1():
    # [R1/normal] Triângulo válido com lados fracionários pequenos para checar arredondamento
    r = triangle_area(0.3, 0.4, 0.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.06, rel=1e-06, abs=1e-06)
