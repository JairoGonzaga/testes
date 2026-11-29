"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef071_triangle_area."""

import math

import pytest

from alvo import triangle_area


def test_c1_r1():
    # [R1/normal] Triângulo retângulo clássico 3-4-5, área 6.00
    r = triangle_area(3, 4, 5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c2_r1():
    # [R1/normal] Triângulo equilátero de lado 2
    r = triangle_area(2, 2, 2)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.73, rel=1e-06, abs=1e-06)


def test_c3_r1():
    # [R1/normal] Triângulo isósceles válido 5-5-6
    r = triangle_area(5, 5, 6)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(12.0, rel=1e-06, abs=1e-06)


def test_c4_r1():
    # [R1/normal] Triângulo com lados decimais válidos
    r = triangle_area(1.5, 2.0, 2.5)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.5, rel=1e-06, abs=1e-06)


def test_c5_r1():
    # [R1/normal] Ordem dos lados não deve alterar o resultado (permutação de 3-4-5)
    r = triangle_area(5, 3, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(6.0, rel=1e-06, abs=1e-06)


def test_c6_r1():
    # [R1/normal] Triângulo escaleno válido 7-8-9
    r = triangle_area(7, 8, 9)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(26.83, rel=1e-06, abs=1e-06)


def test_c7_r1():
    # [R1/normal] Triângulo com lado grande e área arredondada
    r = triangle_area(10, 10, 10)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(43.3, rel=1e-06, abs=1e-06)


def test_c8_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro (1+2=3): não forma triângulo válido, retorna -1
    r = triangle_area(1, 2, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c9_r1():
    # [R1/fronteira] Logo acima da fronteira: 2+2>3 com lados 2,2,3, triângulo válido
    r = triangle_area(2, 2, 3)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(1.98, rel=1e-06, abs=1e-06)


def test_c10_r1():
    # [R1/fronteira] Soma de dois lados igual ao terceiro com 2,3,5: inválido
    r = triangle_area(2, 3, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c11_r1():
    # [R1/fronteira] Logo acima: 2+3>4 com lados 2,3,4, triângulo válido
    r = triangle_area(2, 3, 4)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(2.9, rel=1e-06, abs=1e-06)


def test_c12_r1():
    # [R1/fronteira] Degenerado com um lado zero e outros dois iguais (0+2=2): inválido
    r = triangle_area(0, 2, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c13_r1():
    # [R1/fronteira] Lado pequeno positivo com lados maiores válidos (0.1, 1, 1)
    r = triangle_area(0.1, 1, 1)
    assert type(r).__name__ == 'float'
    assert r == pytest.approx(0.05, rel=1e-06, abs=1e-06)


def test_c14_r1():
    # [R1/invalida] Exemplo da docstring: 1,2,10 não forma triângulo, retorna -1
    r = triangle_area(1, 2, 10)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c15_r1():
    # [R1/invalida] Um lado muito maior que a soma dos outros dois
    r = triangle_area(1, 1, 5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c16_r1():
    # [R1/invalida] Permutação do caso inválido: lado grande na primeira posição
    r = triangle_area(10, 2, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c17_r1():
    # [R1/invalida] Lado do meio é o maior e ainda assim inválido
    r = triangle_area(1, 10, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c18_r1():
    # [R1/invalida] Todos os lados iguais a 1 mas com um lado negativo
    r = triangle_area(-1, 2, 2)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c19_r1():
    # [R1/invalida] Lados todos negativos
    r = triangle_area(-3, -4, -5)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c20_r1():
    # [R1/invalida] Todos os lados zero
    r = triangle_area(0, 0, 0)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c21_r1():
    # [R1/invalida] Lado zero com outros positivos iguais (0+1=1, fronteira degenerada)
    r = triangle_area(0, 1, 1)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c22_r1():
    # [R1/invalida] Lado negativo isolado com demais lados válidos entre si
    r = triangle_area(-1, 3, 3)
    assert type(r).__name__ == 'int'
    assert r == -1


def test_c23_r1():
    # [R1/invalida] Caso com lados 1,1,2 (soma igual ao terceiro), inválido
    r = triangle_area(1, 1, 2)
    assert type(r).__name__ == 'int'
    assert r == -1
