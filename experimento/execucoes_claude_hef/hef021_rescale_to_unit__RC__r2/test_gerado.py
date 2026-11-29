import math

import pytest

from alvo import rescale_to_unit


# R1 — O menor valor vira 0.0, o maior vira 1.0, e os demais são transformados linearmente.


def test_r1_exemplo_da_docstring():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_min_vira_zero_e_max_vira_um():
    resultado = rescale_to_unit([10.0, 20.0, 30.0])
    assert resultado[0] == 0.0
    assert resultado[-1] == 1.0


def test_r1_dois_elementos_minimo_valido():
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]


def test_r1_dois_elementos_ordem_invertida():
    assert rescale_to_unit([5.0, 3.0]) == [1.0, 0.0]


def test_r1_transformacao_linear_com_valores_negativos():
    assert rescale_to_unit([-4.0, -2.0, 0.0, 2.0, 4.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_valores_fracionarios():
    assert rescale_to_unit([0.5, 1.5, 2.5]) == [0.0, 0.5, 1.0]


def test_r1_ordem_original_e_preservada():
    assert rescale_to_unit([3.0, 1.0, 2.0]) == [1.0, 0.0, 0.5]


def test_r1_valores_repetidos_no_meio():
    assert rescale_to_unit([1.0, 3.0, 3.0, 5.0]) == [0.0, 0.5, 0.5, 1.0]


def test_r1_minimo_repetido_mapeia_para_zero():
    assert rescale_to_unit([2.0, 2.0, 4.0]) == [0.0, 0.0, 1.0]


def test_r1_maximo_repetido_mapeia_para_um():
    assert rescale_to_unit([2.0, 4.0, 4.0]) == [0.0, 1.0, 1.0]


def test_r1_retorna_lista_de_mesmo_tamanho():
    entrada = [7.0, 1.0, 4.0, 9.0]
    assert len(rescale_to_unit(entrada)) == len(entrada)


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = [1.0, 2.0, 3.0]
    copia = list(entrada)
    resultado = rescale_to_unit(entrada)
    assert entrada == copia
    assert resultado is not entrada


def test_r1_tipo_de_retorno_e_lista_de_floats():
    resultado = rescale_to_unit([1, 2, 3])
    assert isinstance(resultado, list)
    assert all(isinstance(x, float) for x in resultado)


def test_r1_inteiros_como_entrada():
    assert rescale_to_unit([1, 2, 3, 4, 5]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_r1_valores_grandes():
    assert rescale_to_unit([1e6, 2e6, 3e6]) == [0.0, 0.5, 1.0]


def test_r1_valores_muito_pequenos():
    resultado = rescale_to_unit([1e-6, 2e-6, 3e-6])
    assert resultado[0] == 0.0
    assert resultado[-1] == 1.0
    assert math.isclose(resultado[1], 0.5)


# Caminhos de erro: lista com menos de dois elementos.


def test_r1_lista_vazia_levanta_value_error():
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_lista_com_um_elemento_divide_por_zero():
    # Com um único elemento, max == min e a divisão por zero é levantada.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0])


def test_r1_todos_valores_iguais_divide_por_zero():
    # Todos iguais -> max - min == 0 -> ZeroDivisionError.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([3.0, 3.0, 3.0])


def test_r1_entrada_nao_numerica_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(["a", "b"])


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        rescale_to_unit(None)
