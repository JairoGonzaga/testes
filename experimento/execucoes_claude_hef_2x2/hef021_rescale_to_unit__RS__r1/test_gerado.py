import math

import pytest

from alvo import rescale_to_unit


# R1 — Reescala linear: menor valor vira 0.0, maior vira 1.0.


def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_dois_elementos_minimo_e_maximo():
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]


def test_r1_dois_elementos_invertidos():
    assert rescale_to_unit([5.0, 3.0]) == [1.0, 0.0]


def test_r1_menor_vira_zero_e_maior_vira_um():
    result = rescale_to_unit([-3.0, 7.0, 2.0, 10.0])
    assert result[0] == 0.0  # menor valor (-3.0)
    assert result[3] == 1.0  # maior valor (10.0)


def test_r1_ordem_preservada():
    result = rescale_to_unit([10.0, 0.0, 5.0])
    assert result == [1.0, 0.0, 0.5]


def test_r1_valores_negativos():
    assert rescale_to_unit([-10.0, -5.0, 0.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_fracionarios():
    result = rescale_to_unit([0.1, 0.2, 0.3])
    assert result[0] == pytest.approx(0.0)
    assert result[1] == pytest.approx(0.5)
    assert result[2] == pytest.approx(1.0)


def test_r1_saida_tem_mesmo_tamanho_da_entrada():
    numbers = [4.0, 1.0, 9.0, 2.0, 6.0]
    assert len(rescale_to_unit(numbers)) == len(numbers)


def test_r1_retorna_lista():
    assert isinstance(rescale_to_unit([1.0, 2.0]), list)


def test_r1_inteiros_como_entrada():
    assert rescale_to_unit([1, 2, 3]) == [0.0, 0.5, 1.0]


def test_r1_duplicados_nos_extremos():
    assert rescale_to_unit([2.0, 2.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_r1_valores_intermediarios_duplicados():
    assert rescale_to_unit([0.0, 4.0, 4.0, 8.0]) == [0.0, 0.5, 0.5, 1.0]


def test_r1_valores_grandes():
    result = rescale_to_unit([1e6, 2e6, 3e6])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_r1_valores_muito_proximos():
    result = rescale_to_unit([1.0, 1.0 + 1e-9])
    assert result[0] == 0.0
    assert result[1] == 1.0


# R1 (caminhos de erro) — listas com menos de dois elementos não são suportadas
# pelo código atual: a divisão por (max - min) = 0 levanta ZeroDivisionError,
# e lista vazia levanta ValueError em min().


def test_r1_lista_vazia_levanta_value_error():
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_um_elemento_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([3.0])


def test_r1_todos_iguais_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0, 2.0])


def test_r1_entrada_nao_numerica_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(["a", "b"])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(None)


def test_r1_nan_propaga_para_saida():
    result = rescale_to_unit([1.0, math.nan, 3.0])
    assert all(math.isnan(x) for x in result)
