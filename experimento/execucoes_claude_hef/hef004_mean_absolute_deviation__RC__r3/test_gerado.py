import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_média| em torno da média do conjunto.


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_lista_com_um_elemento_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elementos_iguais_retorna_zero():
    assert mean_absolute_deviation([7.0, 7.0, 7.0]) == 0.0


def test_r1_dois_elementos_simetricos_em_torno_da_media():
    # média = 2.0; desvios absolutos = [1.0, 1.0]
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_valores_negativos():
    # média = -2.0; desvios absolutos = [1.0, 0.0, 1.0]
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_r1_mistura_de_negativos_e_positivos():
    # média = 0.0; MAD = (1 + 1 + 2 + 2) / 4 = 1.5
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5


def test_r1_valores_decimais():
    values = [1.5, 2.5, 3.5]
    # média = 2.5; desvios = [1.0, 0.0, 1.0]; MAD = 2/3
    assert mean_absolute_deviation(values) == pytest.approx(2.0 / 3.0)


def test_r1_valores_inteiros_aceitos_e_resultado_float():
    result = mean_absolute_deviation([1, 2, 3, 4])
    assert result == 1.0
    assert isinstance(result, float)


def test_r1_resultado_nao_negativo():
    assert mean_absolute_deviation([10.0, -10.0, 3.0]) >= 0.0


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    a = mean_absolute_deviation([1.0, 2.0, 3.0, 10.0])
    b = mean_absolute_deviation([10.0, 3.0, 2.0, 1.0])
    assert a == b


def test_r1_escala_multiplicativa():
    base = mean_absolute_deviation([1.0, 2.0, 4.0])
    scaled = mean_absolute_deviation([2.0, 4.0, 8.0])
    assert scaled == pytest.approx(2 * base)


def test_r1_translacao_nao_altera_resultado():
    base = mean_absolute_deviation([1.0, 2.0, 4.0])
    shifted = mean_absolute_deviation([101.0, 102.0, 104.0])
    assert shifted == pytest.approx(base)


def test_r1_valores_grandes():
    result = mean_absolute_deviation([1e12, 2e12])
    assert result == pytest.approx(5e11)


def test_r1_valores_muito_pequenos():
    result = mean_absolute_deviation([1e-12, 3e-12])
    assert result == pytest.approx(1e-12)


# Entradas inválidas — o código atual não as trata explicitamente.


def test_r1_lista_vazia_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])


def test_r1_nan_propaga_para_resultado():
    assert math.isnan(mean_absolute_deviation([1.0, float("nan"), 3.0]))


