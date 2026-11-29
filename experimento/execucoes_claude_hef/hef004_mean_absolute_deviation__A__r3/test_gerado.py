import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_mean|, onde x_mean é a média do conjunto.


def test_r1_exemplo_da_docstring():
    # Regra R1: exemplo oficial da docstring.
    # média = 2.5; desvios absolutos = 1.5, 0.5, 0.5, 1.5; média dos desvios = 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_r1_um_unico_elemento_resulta_em_zero():
    # Regra R1: com um único elemento, x = x_mean, logo o desvio é 0.
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_r1_elementos_iguais_resultam_em_zero():
    # Regra R1: todos os elementos iguais à média produzem desvio zero.
    assert mean_absolute_deviation([3.0, 3.0, 3.0, 3.0]) == pytest.approx(0.0)


def test_r1_conjunto_simples_calculo_manual():
    # Regra R1: média = 2.0; desvios = 1.0, 0.0, 1.0; MAD = 2/3.
    assert mean_absolute_deviation([1.0, 2.0, 3.0]) == pytest.approx(2.0 / 3.0)


def test_r1_valores_negativos():
    # Regra R1: a fórmula usa valor absoluto, funciona com negativos.
    # média = -2.0; desvios = 1.0, 0.0, 1.0; MAD = 2/3.
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_r1_mistura_de_negativos_e_positivos():
    # Regra R1: média = 0.0; desvios absolutos = 2, 1, 1, 2; MAD = 1.5.
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == pytest.approx(1.5)


def test_r1_resultado_nao_depende_da_ordem():
    # Regra R1: a média dos desvios absolutos independe da ordem dos elementos.
    a = mean_absolute_deviation([1.0, 5.0, 2.0, 9.0])
    b = mean_absolute_deviation([9.0, 2.0, 5.0, 1.0])
    assert a == pytest.approx(b)


def test_r1_resultado_e_nao_negativo():
    # Regra R1: sendo média de valores absolutos, o MAD não é negativo.
    assert mean_absolute_deviation([10.0, -4.0, 7.5, 0.0]) >= 0.0


def test_r1_retorna_numero_real():
    # Regra R1: o retorno é do tipo float (valor numérico real).
    resultado = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert isinstance(resultado, float)
    assert not math.isnan(resultado)
