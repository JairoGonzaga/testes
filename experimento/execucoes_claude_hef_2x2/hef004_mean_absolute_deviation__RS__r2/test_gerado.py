import math

import pytest

from alvo import mean_absolute_deviation


# R1: MAD = média de |x - média(x)|


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_lista_com_um_elemento_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elementos_iguais_retorna_zero():
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == 0.0


def test_r1_dois_elementos_simetricos_em_torno_da_media():
    # média 2.0; desvios absolutos [1.0, 1.0]
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_resultado_sempre_nao_negativo():
    assert mean_absolute_deviation([-10.0, 0.0, 10.0]) >= 0.0


def test_r1_valores_negativos():
    # média -2.0; desvios [1.0, 0.0, 1.0] -> média 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2.0 / 3.0)


def test_r1_misturando_negativos_e_positivos():
    # média 0.0; desvios [2.0, 1.0, 1.0, 2.0] -> média 1.5
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5


def test_r1_valores_decimais():
    # média 0.25; desvios [0.25, 0.25, 0.75, 0.75] -> média 0.5
    assert mean_absolute_deviation([0.0, 0.0, 1.0, 0.5]) == pytest.approx(0.5)


def test_r1_inteiros_aceitos_e_resultado_float():
    resultado = mean_absolute_deviation([1, 2, 3, 4])
    assert resultado == 1.0
    assert isinstance(resultado, float)


def test_r1_grandes_valores():
    assert mean_absolute_deviation([1e12, 3e12]) == 1e12


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-12, 3e-12]) == pytest.approx(1e-12)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == 1.0


def test_r1_lista_com_muitos_elementos_sequencia_inteira():
    numeros = [float(i) for i in range(1, 101)]  # média 50.5
    # média dos desvios de 1..100 em torno de 50.5 = 25.0
    assert mean_absolute_deviation(numeros) == pytest.approx(25.0)


# Caminhos de erro (comportamento atual do código para entradas inválidas)


def test_r1_lista_vazia_levanta_zero_division_error():
    # sum([]) / 0 -> ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])


def test_r1_nan_propaga_para_resultado():
    resultado = mean_absolute_deviation([1.0, float("nan"), 3.0])
    assert math.isnan(resultado)


def test_r1_infinito_propaga_para_resultado():
    resultado = mean_absolute_deviation([1.0, float("inf")])
    assert math.isinf(resultado) or math.isnan(resultado)
