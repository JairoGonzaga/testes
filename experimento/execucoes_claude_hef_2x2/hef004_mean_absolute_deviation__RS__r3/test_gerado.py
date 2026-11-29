import math

import pytest

from alvo import mean_absolute_deviation


# R1 - Mean Absolute Deviation: média de |x - média(x)|


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_elemento_unico_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_elemento_unico_zero():
    assert mean_absolute_deviation([0.0]) == 0.0


def test_r1_todos_iguais_retorna_zero():
    assert mean_absolute_deviation([7.0, 7.0, 7.0, 7.0]) == 0.0


def test_r1_dois_elementos_simetricos():
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_dois_elementos_distintos_quaisquer():
    assert mean_absolute_deviation([0.0, 10.0]) == 5.0


def test_r1_lista_com_numeros_negativos():
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == 1.0


def test_r1_mistura_negativos_e_positivos():
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == 1.5


def test_r1_valores_fracionarios():
    assert mean_absolute_deviation([1.5, 2.5, 3.5]) == pytest.approx(2.0 / 3.0)


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e12, 2e12, 3e12, 4e12]) == pytest.approx(1e12)


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-12, 2e-12, 3e-12, 4e-12]) == pytest.approx(1e-12)


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    a = mean_absolute_deviation([1.0, 5.0, 2.0, 9.0])
    b = mean_absolute_deviation([9.0, 2.0, 5.0, 1.0])
    assert a == b


def test_r1_retorna_float():
    assert isinstance(mean_absolute_deviation([1.0, 2.0, 3.0]), float)


def test_r1_resultado_nao_negativo():
    assert mean_absolute_deviation([-10.0, 0.0, 10.0]) >= 0.0


def test_r1_inteiros_sao_aceitos_e_retornam_float():
    resultado = mean_absolute_deviation([1, 2, 3, 4])
    assert resultado == 1.0
    assert isinstance(resultado, float)


def test_r1_resultado_finito_para_entrada_finita():
    assert math.isfinite(mean_absolute_deviation([1.0, 2.0, 3.0]))


# R1 - Entradas inválidas (comportamento atual do código)


def test_r1_lista_vazia_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        mean_absolute_deviation([1.0, "2", 3.0])
