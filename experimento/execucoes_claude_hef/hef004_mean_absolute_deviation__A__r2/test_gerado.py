import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_mean|, em torno da média do conjunto.

def test_r1_exemplo_da_docstring():
    # Média = 2.5; desvios absolutos = 1.5, 0.5, 0.5, 1.5; média dos desvios = 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_r1_conjunto_simetrico_em_torno_da_media():
    # Média = 3.0; desvios = 2, 1, 0, 1, 2; média = 6/5 = 1.2
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)


def test_r1_valores_iguais_resultam_em_zero():
    # Todos iguais à média: nenhum desvio, MAD = 0
    assert mean_absolute_deviation([5.0, 5.0, 5.0]) == pytest.approx(0.0)


def test_r1_elemento_unico_resulta_em_zero():
    # Um único elemento coincide com a média: MAD = 0
    assert mean_absolute_deviation([7.5]) == pytest.approx(0.0)


def test_r1_usa_valor_absoluto_dos_desvios():
    # Média = 0.0; desvios absolutos = 2, 2 -> MAD = 2.0
    # (se os desvios não fossem em módulo, a média seria 0)
    assert mean_absolute_deviation([-2.0, 2.0]) == pytest.approx(2.0)


def test_r1_numeros_negativos():
    # Média = -2.0; desvios absolutos = 1, 1 -> MAD = 1.0
    assert mean_absolute_deviation([-3.0, -1.0]) == pytest.approx(1.0)


def test_r1_resultado_independe_da_ordem_dos_elementos():
    a = mean_absolute_deviation([1.0, 4.0, 2.0, 9.0])
    b = mean_absolute_deviation([9.0, 2.0, 4.0, 1.0])
    assert a == pytest.approx(b)


def test_r1_valores_fracionarios():
    # Média = 0.5; desvios absolutos = 0.25, 0.25, 0.25, 0.25 -> MAD = 0.25
    assert mean_absolute_deviation([0.25, 0.25, 0.75, 0.75]) == pytest.approx(0.25)


def test_r1_resultado_nunca_negativo():
    result = mean_absolute_deviation([-10.0, 3.0, 7.0, 0.5])
    assert result >= 0.0
