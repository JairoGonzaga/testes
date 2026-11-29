import math

import pytest

from alvo import mean_absolute_deviation


# R1 — MAD = média de |x - x_média| em torno da média do conjunto.

def test_r1_exemplo_da_docstring():
    # Caso documentado: média = 2.5, desvios = [1.5, 0.5, 0.5, 1.5], MAD = 1.0
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == pytest.approx(1.0)


def test_r1_elemento_unico_resulta_em_zero():
    # Um único valor coincide com a média, logo o desvio é zero.
    assert mean_absolute_deviation([5.0]) == pytest.approx(0.0)


def test_r1_valores_iguais_resultam_em_zero():
    # Todos os elementos iguais à média: nenhum desvio.
    assert mean_absolute_deviation([7.0, 7.0, 7.0]) == pytest.approx(0.0)


def test_r1_resultado_e_sempre_nao_negativo():
    # Por ser média de valores absolutos, o MAD não pode ser negativo.
    assert mean_absolute_deviation([-3.0, 10.0, 0.5, -7.25]) >= 0.0


def test_r1_valores_negativos():
    # Média = -2.0, desvios = [1.0, 1.0, 1.0, 1.0] -> MAD = 1.0
    assert mean_absolute_deviation([-1.0, -3.0, -1.0, -3.0]) == pytest.approx(1.0)


def test_r1_media_com_valores_mistos_positivos_e_negativos():
    # Média = 0.0, desvios absolutos = [2.0, 1.0, 1.0, 2.0] -> MAD = 1.5
    assert mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0]) == pytest.approx(1.5)


def test_r1_dois_elementos_distintos():
    # Média = 3.0, desvios = [2.0, 2.0] -> MAD = 2.0
    assert mean_absolute_deviation([1.0, 5.0]) == pytest.approx(2.0)


def test_r1_assimetria_nao_altera_o_calculo_do_desvio_medio():
    # Média = 3.0, desvios = [2.0, 1.0, 0.0, 6.0] -> MAD = 9/4 = 2.25
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 9.0]) == pytest.approx(2.25)


def test_r1_resultado_independe_da_ordem_dos_elementos():
    a = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    b = mean_absolute_deviation([4.0, 1.0, 3.0, 2.0])
    assert a == pytest.approx(b)


def test_r1_escala_proporcional():
    # Multiplicar todos os valores por k multiplica o MAD por |k|.
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert mean_absolute_deviation([10.0, 20.0, 30.0, 40.0]) == pytest.approx(base * 10)


def test_r1_translacao_nao_altera_o_resultado():
    # Somar uma constante a todos os valores desloca a média, mas não os desvios.
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert mean_absolute_deviation([101.0, 102.0, 103.0, 104.0]) == pytest.approx(base)


def test_r1_retorna_valor_numerico_float():
    resultado = mean_absolute_deviation([1.0, 2.0, 3.0])
    assert isinstance(resultado, float)
    assert not math.isnan(resultado)
