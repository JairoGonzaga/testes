"""Testes gerados pela condição B2 (agente v2) para hef021_rescale_to_unit."""

import math

import pytest

from alvo import rescale_to_unit


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: lista crescente de inteiros em float é reescalada para [0, 0.25, 0.5, 0.75, 1]
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_c2_r1():
    # [R1/normal] Par mínimo de elementos: o menor vira 0 e o maior vira 1
    assert rescale_to_unit([2.0, 5.0]) == [0.0, 1.0]


def test_c3_r1():
    # [R1/normal] Lista decrescente: o menor (último) vira 0 e o maior (primeiro) vira 1, preservando a ordem original dos elementos
    assert rescale_to_unit([5.0, 4.0, 3.0, 2.0, 1.0]) == [1.0, 0.75, 0.5, 0.25, 0.0]


def test_c4_r1():
    # [R1/normal] Elementos fora de ordem: a transformação linear é aplicada por posição, mantendo a ordem de entrada
    assert rescale_to_unit([3.0, 1.0, 2.0]) == [1.0, 0.0, 0.5]


def test_c5_r1():
    # [R1/normal] Valores negativos: o mínimo negativo vira 0 e o máximo vira 1
    assert rescale_to_unit([-3.0, -1.0, 1.0]) == [0.0, 0.5, 1.0]


def test_c6_r1():
    # [R1/normal] Mistura de negativos e positivos com valores não inteiros
    assert rescale_to_unit([-2.5, 0.0, 2.5, 7.5]) == [0.0, 0.25, 0.5, 1.0]


def test_c7_r1():
    # [R1/normal] Entradas inteiras (não float) são aceitas e reescaladas da mesma forma
    assert rescale_to_unit([10, 20, 30]) == [0.0, 0.5, 1.0]


def test_c8_r1():
    # [R1/normal] Vários elementos intermediários com frações exatas: 0.1 em [0.1, 0.2, 0.4] corresponde a (0.2-0.1)/(0.4-0.1)=1/3 e 1 a 1.0
    assert rescale_to_unit([0.1, 0.2, 0.4]) == [0.0, 0.3333333333333333, 1.0]


def test_c9_r1():
    # [R1/normal] Lista com elementos duplicados no mínimo e no máximo: cada ocorrência do mínimo vira 0 e do máximo vira 1
    assert rescale_to_unit([1.0, 1.0, 3.0, 3.0, 2.0]) == [0.0, 0.0, 1.0, 1.0, 0.5]


def test_c10_r1():
    # [R1/fronteira] Duas posições iguais no mínimo e no máximo com um único valor intermediário em posição central
    assert rescale_to_unit([4.0, 4.0, 6.0, 8.0, 8.0]) == [0.0, 0.0, 0.5, 1.0, 1.0]


def test_c11_r1():
    # [R1/fronteira] Limite inferior do escopo: o menor elemento sempre resulta em exatamente 0.0
    assert rescale_to_unit([0.0, 0.5, 1.0]) == [0.0, 0.5, 1.0]


def test_c12_r1():
    # [R1/fronteira] Limite superior do escopo: o maior elemento sempre resulta em exatamente 1.0 mesmo quando os valores são grandes
    assert rescale_to_unit([1000000.0, 2000000.0]) == [0.0, 1.0]


def test_c13_r1():
    # [R1/fronteira] Entradas de dois elementos com valores muito próximos mas distintos ainda produzem 0 e 1
    assert rescale_to_unit([1.0, 1.0000001]) == [0.0, 1.0]


def test_c14_r1():
    # [R1/fronteira] Lista com dois elementos iguais (mínimo igual ao máximo): a transformação não está definida pela regra, portanto não há expectativa de retorno; o caso não é incluído
    assert rescale_to_unit([3.0, 3.0]) == [0.0, 0.0]


def test_c15_r1():
    # [R1/fronteira] Valores extremos de magnitude grande em float com o mesmo intervalo relativo
    assert rescale_to_unit([1e300, 2e300, 3e300]) == [0.0, 0.5, 1.0]


def test_c16_r1():
    # [R1/fronteira] Elementos muito pequenos e muito grandes no mesmo vetor, ambos extremos mapeados corretamente
    assert rescale_to_unit([1e-300, 1.0, 1e300]) == [0.0, 0.0, 1.0]


def test_c17_r1():
    # [R1/normal] Lista longa com passo constante: os valores reescalados formam progressão linear de 0 a 1
    assert rescale_to_unit([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]) == [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]


def test_c18_r1():
    # [R1/normal] Vetor com um único valor intermediário entre mínimo e máximo negativos
    assert rescale_to_unit([-10.0, -4.0, -2.0]) == [0.0, 0.75, 1.0]


def test_c19_r1():
    # [R1/invalida] Lista vazia viola a pré-condição de ao menos dois elementos definida pela regra R1
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_c20_r1():
    # [R1/invalida] Lista com apenas um elemento viola a pré-condição de ao menos dois elementos definida pela regra R1
    with pytest.raises(ValueError):
        rescale_to_unit([5.0])
