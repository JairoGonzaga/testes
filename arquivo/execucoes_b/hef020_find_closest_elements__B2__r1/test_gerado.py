"""Testes gerados pela condição B2 (agente v2) para hef020_find_closest_elements."""

import math

import pytest

from alvo import find_closest_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: par mais próximo com elemento não repetido (2.0 e 2.2), retornado em ordem crescente
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: valores repetidos — o par mais próximo é o próprio valor duplicado (2.0, 2.0)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_c3_r1():
    # [R1/normal] Lista com exatamente dois elementos (menor limite válido); devolve os dois em ordem crescente
    assert find_closest_elements([5.0, 1.0]) == (1.0, 5.0)


def test_c4_r1():
    # [R1/normal] Par mais próximo está no início da lista, não nos extremos
    assert find_closest_elements([10.0, 1.0, 9.0, 20.0]) == (9.0, 10.0)


def test_c5_r1():
    # [R1/normal] Par mais próximo no final da lista
    assert find_closest_elements([1.0, 50.0, 100.0, 7.0, 7.5]) == (7.0, 7.5)


def test_c6_r1():
    # [R1/normal] Números negativos: par mais próximo entre negativos
    assert find_closest_elements([-10.0, -3.0, -2.5, 4.0]) == (-3.0, -2.5)


def test_c7_r1():
    # [R1/normal] Par mais próximo cruzando zero (um negativo e um positivo)
    assert find_closest_elements([-1.0, 0.4, 8.0, 0.6]) == (0.4, 0.6)


def test_c8_r1():
    # [R1/normal] Lista com elementos desordenados; a saída deve ser ordenada (menor, maior) independentemente da posição original
    assert find_closest_elements([9.0, 3.0, 1.0, 3.2]) == (3.0, 3.2)


def test_c9_r1():
    # [R1/normal] Valores de ponto flutuante muito próximos (diferença pequena) são identificados como o par mais próximo
    assert find_closest_elements([0.1, 0.3, 0.30001, 0.9]) == (0.3, 0.30001)


def test_c10_r1():
    # [R1/normal] Números inteiros passados como float representam o mesmo caso de ordenação
    assert find_closest_elements([100.0, 42.0, 7.0, 43.0]) == (42.0, 43.0)


def test_c11_r1():
    # [R1/normal] Vários valores iguais a um mesmo número: qualquer par de iguais é o mais próximo (diferença zero)
    assert find_closest_elements([3.0, 8.0, 3.0, 1.0]) == (3.0, 3.0)


def test_c12_r1():
    # [R1/normal] Lista com mais elementos, par mais próximo no meio
    assert find_closest_elements([15.0, 2.0, 88.0, 5.5, 40.0, 5.6, 99.0]) == (5.5, 5.6)


def test_c13_r1():
    # [R1/fronteira] Dois elementos iguais (diferença zero) — menor caso de empate/repetição
    assert find_closest_elements([4.0, 4.0]) == (4.0, 4.0)


def test_c14_r1():
    # [R1/fronteira] Lista de comprimento exatamente 2 com valores negativos — limite inferior do tamanho válido
    assert find_closest_elements([-7.5, -2.0]) == (-7.5, -2.0)


def test_c15_r1():
    # [R1/fronteira] Lista de comprimento 3: o par mais próximo deve ser encontrado mesmo com o menor número possível de pares
    assert find_closest_elements([1.0, 1.0001, 1000.0]) == (1.0, 1.0001)


def test_c16_r1():
    # [R1/normal] Números grandes em magnitude com diferença relativa pequena
    assert find_closest_elements([1000000.0, 5.0, 1000001.0]) == (1000000.0, 1000001.0)


def test_c17_r1():
    # [R1/normal] Par mais próximo com elementos separados por um único valor intermediário
    assert find_closest_elements([2.0, 9.0, 5.0, 20.0]) == (2.0, 5.0)


def test_c18_r1():
    # [R1/normal] Ordem de saída é sempre (menor, maior) mesmo quando o maior aparece antes na lista
    assert find_closest_elements([6.0, 6.3, 0.0]) == (6.0, 6.3)


def test_c19_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de comprimento mínimo dois; a regra não define retorno para essa entrada, então a exceção é verificada como comportamento de rejeição
    with pytest.raises(ValueError):
        find_closest_elements([])


def test_c20_r1():
    # [R1/invalida] Lista com um único elemento viola o comprimento mínimo de dois (limite inferior logo abaixo do válido)
    with pytest.raises(ValueError):
        find_closest_elements([3.5])


def test_c21_r1():
    # [R1/normal] Combinação não coberta: mais de um par empatado na mesma diferença mínima; o primeiro par de menor valor deve ser devolvido em ordem crescente
    assert find_closest_elements([10.0, 1.0, 5.0, 3.0, 7.0]) == (1.0, 3.0)
