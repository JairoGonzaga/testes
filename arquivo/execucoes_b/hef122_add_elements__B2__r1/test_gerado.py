"""Testes gerados pela condição B2 (agente v2) para hef122_add_elements."""

import math

import pytest

from alvo import add_elements


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: soma apenas de elementos com até dois dígitos nos primeiros k=4 elementos (21 + 3)
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_c2_r1():
    # [R1/normal] Todos os elementos com um dígito nos primeiros k; soma simples
    assert add_elements([1, 2, 3, 4, 5], 5) == 15


def test_c3_r1():
    # [R1/normal] Nenhum elemento dos primeiros k tem até dois dígitos; retorno deve ser 0
    assert add_elements([100, 200, 300], 3) == 0


def test_c4_r1():
    # [R1/normal] Elementos além da posição k com até dois dígitos não devem ser somados
    assert add_elements([1, 2, 100, 5, 6], 2) == 3


def test_c5_r1():
    # [R1/normal] Apenas o primeiro elemento é considerado com k=1
    assert add_elements([7, 8, 9], 1) == 7


def test_c6_r1():
    # [R1/normal] Mistura de elementos válidos e inválidos dentro dos primeiros k
    assert add_elements([10, 500, 20, 3000, 30], 5) == 60


def test_c7_r1():
    # [R1/normal] Número com exatamente dois dígitos (99) é incluído na soma
    assert add_elements([99, 100], 2) == 99


def test_c8_r1():
    # [R1/fronteira] Limite superior de dois dígitos: 99 incluído e 100 (três dígitos) excluído
    assert add_elements([100, 99, 100], 3) == 99


def test_c9_r1():
    # [R1/fronteira] Limite inferior de um dígito: 0 é um elemento com no máximo dois dígitos
    assert add_elements([0, 5], 2) == 5


def test_c10_r1():
    # [R1/fronteira] Limite de posição: k igual a len(arr) soma todos os elementos válidos
    assert add_elements([1, 22, 333], 3) == 23


def test_c11_r1():
    # [R1/fronteira] Limite de posição: k=len(arr)-1 deixa de fora o último elemento válido
    assert add_elements([1, 22, 5], 2) == 23


def test_c12_r1():
    # [R1/fronteira] Array de tamanho mínimo (1 elemento) com k=1 e elemento válido
    assert add_elements([42], 1) == 42


def test_c13_r1():
    # [R1/fronteira] Array de tamanho mínimo (1 elemento) com elemento de três dígitos
    assert add_elements([1000], 1) == 0


def test_c14_r1():
    # [R1/normal] Números negativos com até dois dígitos (em valor absoluto) são considerados
    assert add_elements([-5, -99, -100, 3], 4) == -1


def test_c15_r1():
    # [R1/normal] Array de tamanho máximo (100 elementos) com k=100 e todos os elementos válidos
    assert add_elements([1]*100, 100) == 100


def test_c16_r1():
    # [R1/normal] Array de tamanho máximo com k=1 considera somente o primeiro elemento
    assert add_elements([9]+[1]*99, 1) == 9


def test_c17_r1():
    # [R1/normal] Array com todos os elementos de três dígitos retorna 0
    assert add_elements([100, 200, 300, 400], 4) == 0


def test_c18_r1():
    # [R1/normal] Elementos repetidos com até dois dígitos são somados individualmente
    assert add_elements([11, 11, 11, 11], 4) == 44


def test_c19_r1():
    # [R1/normal] Soma de elementos válidos em posições intercaladas dentro de k
    assert add_elements([1, 1000, 2, 2000, 3, 3000], 5) == 6


def test_c20_r1():
    # [R1/normal] Valor zero dentro dos primeiros k contribui com zero para a soma
    assert add_elements([0, 0, 12, 500], 4) == 12


def test_c21_r1():
    # [R1/normal] Negativos e positivos válidos somados juntos
    assert add_elements([-10, 15, -200, 30], 3) == 35


def test_c22_r1():
    # [R1/invalida] k igual a zero está fora da restrição 1 <= k
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 0)


def test_c23_r1():
    # [R1/invalida] k maior que len(arr) está fora da restrição k <= len(arr)
    with pytest.raises(ValueError):
        add_elements([1, 2, 3], 4)


def test_c24_r1():
    # [R1/invalida] Array vazio está fora da restrição 1 <= len(arr)
    with pytest.raises(ValueError):
        add_elements([], 1)
