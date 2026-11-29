import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - média(x)|


def test_r1_exemplo_da_docstring():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_r1_elemento_unico_retorna_zero():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_r1_todos_iguais_retorna_zero():
    assert mean_absolute_deviation([2.5, 2.5, 2.5, 2.5]) == 0.0


def test_r1_dois_elementos_simetricos():
    # média = 0; desvios absolutos = 2 e 2
    assert mean_absolute_deviation([-2.0, 2.0]) == 2.0


def test_r1_dois_elementos_assimetricos():
    # média = 2.0; desvios = 1.0 e 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0


def test_r1_valores_com_sinais_mistos():
    # média = 0.0; desvios = 3, 1, 1, 3
    assert mean_absolute_deviation([-3.0, -1.0, 1.0, 3.0]) == 2.0


def test_r1_valores_decimais():
    # média = 2.0; desvios = 0.5, 0.5, 0.0, 1.0 -> soma 2.0 / 4 = 0.5
    assert mean_absolute_deviation([1.5, 2.5, 2.0, 3.0]) == pytest.approx(0.5)


def test_r1_valores_inteiros_aceitos():
    # Entradas inteiras são aceitas (Python converte na divisão)
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0


def test_r1_resultado_nao_negativo():
    resultado = mean_absolute_deviation([-10.0, 0.0, 7.0, 13.0])
    assert resultado >= 0.0


def test_r1_invariante_a_deslocamento():
    # MAD não muda ao somar uma constante a todos os elementos
    base = [1.0, 4.0, 6.0, 9.0]
    deslocada = [x + 100.0 for x in base]
    assert mean_absolute_deviation(deslocada) == pytest.approx(
        mean_absolute_deviation(base)
    )


def test_r1_escala_multiplicativa():
    # MAD escala linearmente com fator multiplicativo
    base = [1.0, 2.0, 3.0, 10.0]
    escalada = [x * 3.0 for x in base]
    assert mean_absolute_deviation(escalada) == pytest.approx(
        3.0 * mean_absolute_deviation(base)
    )


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == mean_absolute_deviation(
        [1.0, 2.0, 3.0, 4.0]
    )


def test_r1_valores_grandes():
    assert mean_absolute_deviation([1e6, 2e6, 3e6, 4e6]) == 1e6


def test_r1_valores_muito_pequenos():
    assert mean_absolute_deviation([1e-9, 2e-9, 3e-9, 4e-9]) == pytest.approx(1e-9)


# Entradas inválidas — comportamento atual


def test_r1_lista_vazia_levanta_zero_division_error():
    # len(numbers) == 0 -> divisão por zero em sum(numbers) / len(numbers)
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_r1_none_levanta_type_error():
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
