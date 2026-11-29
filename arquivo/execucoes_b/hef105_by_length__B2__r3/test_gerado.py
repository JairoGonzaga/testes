"""Testes gerados pela condição B2 (agente v2) para hef105_by_length."""

import math

import pytest

from alvo import by_length


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: ordena, inverte e converte dígitos para nomes
    assert by_length([2, 1, 1, 4, 5, 8, 2, 3]) == ['Eight', 'Five', 'Four', 'Three', 'Two', 'Two', 'One', 'One']


def test_c2_r1():
    # [R1/normal] Array vazio deve retornar lista vazia
    assert by_length([]) == []


def test_c3_r1():
    # [R1/normal] Números fora de 1..9 (negativo, zero e >9) são ignorados
    assert by_length([1, -1, 55]) == ['One']


def test_c4_r1():
    # [R1/normal] Apenas um elemento válido 9 deve virar 'Nine'
    assert by_length([9]) == ['Nine']


def test_c5_r1():
    # [R1/normal] Todos os dígitos de 1 a 9 em ordem embaralhada: ordenação, inversão e mapeamento completo
    assert by_length([3, 7, 1, 9, 4, 6, 2, 8, 5]) == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c6_r1():
    # [R1/normal] Elementos repetidos são mantidos após ordenação e inversão
    assert by_length([5, 5, 5]) == ['Five', 'Five', 'Five']


def test_c7_r1():
    # [R1/normal] Lista somente com valores fora do intervalo resulta em lista vazia
    assert by_length([0, 10, -5, 100]) == []


def test_c8_r1():
    # [R1/normal] Ordem de entrada decrescente: ordenação crescente seguida de inversão
    assert by_length([9, 8, 7, 6, 5, 4, 3, 2, 1]) == ['Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c9_r1():
    # [R1/fronteira] Limite inferior válido: 1 é incluído e vira 'One'
    assert by_length([1]) == ['One']


def test_c10_r1():
    # [R1/fronteira] Logo abaixo do limite inferior: 0 é ignorado
    assert by_length([0]) == []


def test_c11_r1():
    # [R1/fronteira] Limite superior válido: 9 é incluído e vira 'Nine'
    assert by_length([9]) == ['Nine']


def test_c12_r1():
    # [R1/fronteira] Logo acima do limite superior: 10 é ignorado
    assert by_length([10]) == []


def test_c13_r1():
    # [R1/fronteira] Mistura de limites: 0 e 10 ignorados, 1 e 9 mantidos
    assert by_length([0, 1, 9, 10]) == ['Nine', 'One']


def test_c14_r1():
    # [R1/fronteira] Limite negativo: -1 é ignorado enquanto 1 é mantido
    assert by_length([-1, 1]) == ['One']


def test_c15_r1():
    # [R1/normal] Valores muito grandes e muito negativos são ignorados
    assert by_length([1000, -1000, 2]) == ['Two']


def test_c16_r1():
    # [R1/normal] Lista com um único elemento fora do intervalo resulta em vazio
    assert by_length([-3]) == []


def test_c17_r1():
    # [R1/normal] Mistura de válidos e inválidos com repetições e ignorados intercalados
    assert by_length([4, 0, 4, 12, 1, -2, 1]) == ['Four', 'Four', 'One', 'One']


def test_c18_r1():
    # [R1/normal] Valores grandes de 10**30 são ignorados e não afetam o resultado
    assert by_length([10**30, 3]) == ['Three']


def test_c19_r1():
    # [R1/normal] Entrada de tamanho maior com todos os valores válidos repetidos
    assert by_length([1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3]) == ['Three', 'Two', 'One', 'Nine', 'Eight', 'Seven', 'Six', 'Five', 'Four', 'Three', 'Two', 'One']


def test_c20_r1():
    # [R1/invalida] Entrada que não é lista (None) deve levantar exceção
    with pytest.raises(TypeError):
        by_length(None)
