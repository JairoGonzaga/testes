import math

import pytest

from alvo import rescale_to_unit


# R1 — Transformação linear: menor valor -> 0.0, maior valor -> 1.0

def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_menor_valor_vira_zero_e_maior_vira_um():
    result = rescale_to_unit([10.0, 20.0, 30.0])
    assert result[0] == 0.0
    assert result[-1] == 1.0


def test_r1_dois_elementos_minimo_suportado():
    assert rescale_to_unit([3.0, 7.0]) == [0.0, 1.0]


def test_r1_dois_elementos_em_ordem_inversa():
    assert rescale_to_unit([7.0, 3.0]) == [1.0, 0.0]


def test_r1_transformacao_linear_preserva_proporcoes():
    result = rescale_to_unit([0.0, 1.0, 4.0])
    assert result == [0.0, 0.25, 1.0]


def test_r1_ordem_original_e_preservada():
    result = rescale_to_unit([5.0, 1.0, 3.0])
    assert result == [1.0, 0.0, 0.5]


def test_r1_maior_valor_nao_esta_no_fim():
    result = rescale_to_unit([2.0, 9.0, 4.0])
    assert result == [0.0, 1.0, 2.0 / 7.0]


def test_r1_menor_valor_nao_esta_no_inicio():
    result = rescale_to_unit([4.0, 2.0, 6.0])
    assert result == [0.5, 0.0, 1.0]


def test_r1_numeros_negativos():
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_r1_intervalo_cruza_zero():
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_decimais():
    result = rescale_to_unit([0.1, 0.2, 0.3])
    assert result[0] == 0.0
    assert result[-1] == 1.0
    assert math.isclose(result[1], 0.5)


def test_r1_valores_inteiros_retornam_floats():
    result = rescale_to_unit([1, 2, 3])
    assert result == [0.0, 0.5, 1.0]
    assert all(isinstance(x, float) for x in result)


def test_r1_valores_repetidos_no_meio():
    assert rescale_to_unit([1.0, 5.0, 5.0, 9.0]) == [0.0, 0.5, 0.5, 1.0]


def test_r1_valores_repetidos_nos_extremos():
    assert rescale_to_unit([1.0, 1.0, 9.0, 9.0]) == [0.0, 0.0, 1.0, 1.0]


def test_r1_valor_grande_em_escala():
    assert rescale_to_unit([1e6, 2e6, 3e6]) == [0.0, 0.5, 1.0]


def test_r1_valor_pequeno_em_escala():
    assert rescale_to_unit([1e-6, 2e-6, 3e-6]) == pytest.approx([0.0, 0.5, 1.0])


def test_r1_tamanho_da_saida_igual_a_entrada():
    numbers = [3.0, 1.0, 4.0, 1.5, 9.0]
    assert len(rescale_to_unit(numbers)) == len(numbers)


def test_r1_nao_modifica_lista_original():
    numbers = [1.0, 2.0, 3.0]
    rescale_to_unit(numbers)
    assert numbers == [1.0, 2.0, 3.0]


def test_r1_retorna_nova_lista():
    numbers = [1.0, 2.0, 3.0]
    result = rescale_to_unit(numbers)
    assert result is not numbers


def test_r1_todos_os_valores_no_intervalo_unitario():
    result = rescale_to_unit([-7.0, 2.5, 3.0, 11.0, 0.0])
    assert all(0.0 <= x <= 1.0 for x in result)


# Entradas inválidas / limites (comportamento atual da implementação)

def test_r1_lista_vazia_levanta_value_error():
    # min() de lista vazia levanta ValueError
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_um_elemento_levanta_zero_division_error():
    # max - min == 0 -> divisão por zero
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0])


def test_r1_todos_iguais_levanta_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0, 2.0])


def test_r1_lista_com_nan_nao_retorna_intervalo_unitario():
    # Comportamento atual com NaN: min/max não são confiáveis; não deve levantar
    # exceção para entradas com NaN, mas o resultado contém NaN.
    result = rescale_to_unit([1.0, float("nan"), 3.0])
    assert len(result) == 3
    assert any(math.isnan(x) for x in result)
