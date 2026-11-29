import math

import pytest

from alvo import rescale_to_unit


# R1 — Transformação linear: menor valor vira 0, maior vira 1.

def test_r1_exemplo_da_docstring():
    # Caso do exemplo oficial da especificação.
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(
        [0.0, 0.25, 0.5, 0.75, 1.0]
    )


def test_r1_menor_vira_zero_e_maior_vira_um():
    resultado = rescale_to_unit([10.0, 20.0, 30.0])
    assert resultado[0] == pytest.approx(0.0)
    assert resultado[-1] == pytest.approx(1.0)


def test_r1_transformacao_linear_preserva_proporcoes():
    # Transformação linear: diferenças proporcionais são mantidas.
    entrada = [2.0, 4.0, 7.0, 11.0]
    resultado = rescale_to_unit(entrada)
    intervalo = max(entrada) - min(entrada)
    esperado = [(x - min(entrada)) / intervalo for x in entrada]
    assert resultado == pytest.approx(esperado)


def test_r1_dois_elementos_minimo_permitido():
    # Limite inferior de entrada válida (pelo menos dois elementos).
    assert rescale_to_unit([3.0, 7.0]) == pytest.approx([0.0, 1.0])


def test_r1_ordem_original_e_mantida():
    entrada = [5.0, 1.0, 3.0]
    resultado = rescale_to_unit(entrada)
    assert resultado == pytest.approx([1.0, 0.0, 0.5])


def test_r1_valores_negativos():
    resultado = rescale_to_unit([-4.0, -2.0, 0.0, 4.0])
    assert resultado == pytest.approx([0.0, 1 / 3, 2 / 3, 1.0])


def test_r1_valores_repetidos_com_minimo_e_maximo():
    resultado = rescale_to_unit([1.0, 3.0, 3.0, 1.0, 5.0])
    assert resultado == pytest.approx([0.0, 0.5, 0.5, 0.0, 1.0])


def test_r1_resultado_sempre_dentro_do_intervalo_unitario():
    resultado = rescale_to_unit([-100.0, 0.0, 17.5, 250.0, 999.0])
    assert all(0.0 <= x <= 1.0 for x in resultado)
    assert min(resultado) == pytest.approx(0.0)
    assert max(resultado) == pytest.approx(1.0)


def test_r1_retorna_lista_do_mesmo_tamanho():
    entrada = [1.0, 2.0, 3.0, 4.0]
    resultado = rescale_to_unit(entrada)
    assert isinstance(resultado, list)
    assert len(resultado) == len(entrada)


def test_r1_escala_grande_de_valores():
    entrada = [1e6, 2e6, 3e6]
    assert rescale_to_unit(entrada) == pytest.approx([0.0, 0.5, 1.0])
