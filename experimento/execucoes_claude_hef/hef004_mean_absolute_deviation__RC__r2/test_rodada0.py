import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - média(x)|


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_lista_com_um_unico_elemento_resulta_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elementos_iguais_resultam_zero():
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == 0.0


def test_r1_dois_elementos_simetricos_em_torno_da_media():
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_valores_negativos():
    assert mean_absolute_deviation([-1.0, -3.0]) == 1.0


def test_r1_mistura_de_negativos_e_positivos():
    # média = 0.0; desvios absolutos = 2, 1, 0, 1, 2 -> média 1.2
    assert mean_absolute_deviation([-2.0, -1.0, 0.0, 1.0, 2.0]) == pytest.approx(1.2)




def test_r1_resultado_e_sempre_nao_negativo():
    assert mean_absolute_deviation([10.0, -10.0, 3.0]) >= 0.0


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    a = mean_absolute_deviation([1.0, 2.0, 3.0, 10.0])
    b = mean_absolute_deviation([10.0, 3.0, 2.0, 1.0])
    assert a == pytest.approx(b)


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e6, 2e6, 3e6, 4e6]) == pytest.approx(1e6)


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-6, 3e-6]) == pytest.approx(1e-6)


# Entradas inválidas — comportamento atual do código


def test_r1_lista_vazia_levanta_zero_division_error():
    # sum([]) / 0 -> ZeroDivisionError ao calcular a média
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])


def test_r1_inteiros_sao_aceitos_e_produzem_float_equivalente():
    result = mean_absolute_deviation([1, 2, 3, 4])
    assert result == 1.0
    assert isinstance(result, float)


def test_r1_nan_propaga_para_resultado():
    result = mean_absolute_deviation([1.0, float("nan"), 3.0])
    assert math.isnan(result)


def test_r1_infinito_propaga_para_resultado():
    result = mean_absolute_deviation([1.0, float("inf")])
    assert math.isnan(result) or math.isinf(result)
