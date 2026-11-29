import math

import pytest

from alvo import rescale_to_unit


# R1 — Reescala linear: menor valor vira 0.0 e maior vira 1.0.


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


def test_r1_ordem_original_preservada():
    # Saída mantém a posição de cada elemento de entrada.
    result = rescale_to_unit([5.0, 1.0, 3.0])
    assert result == [1.0, 0.0, 0.5]


def test_r1_valores_negativos():
    assert rescale_to_unit([-10.0, -5.0, 0.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_mistos_positivos_e_negativos():
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_r1_valores_fracionarios():
    result = rescale_to_unit([0.1, 0.2, 0.3])
    assert result[0] == 0.0
    assert result[2] == 1.0
    assert math.isclose(result[1], 0.5, rel_tol=1e-9)


def test_r1_valores_repetidos_entre_extremos():
    assert rescale_to_unit([1.0, 2.0, 2.0, 3.0]) == [0.0, 0.5, 0.5, 1.0]


def test_r1_varios_elementos_iguais_aos_extremos():
    assert rescale_to_unit([1.0, 1.0, 3.0, 3.0]) == [0.0, 0.0, 1.0, 1.0]


def test_r1_lista_com_um_elemento_levanta_zero_division():
    # Caminho com max == min: divisão por zero no código atual.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([4.0])


def test_r1_todos_valores_iguais_levanta_zero_division():
    # max - min == 0 -> ZeroDivisionError.
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0, 2.0])


def test_r1_lista_vazia_levanta_value_error():
    # min() de lista vazia levanta ValueError.
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_r1_retorna_lista_do_mesmo_tamanho():
    entrada = [9.0, 1.0, 4.0, 2.0, 7.0]
    assert len(rescale_to_unit(entrada)) == len(entrada)


def test_r1_retorna_tipo_lista():
    assert isinstance(rescale_to_unit([1.0, 2.0]), list)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [3.0, 1.0, 2.0]
    copia = list(entrada)
    rescale_to_unit(entrada)
    assert entrada == copia


def test_r1_aceita_inteiros_e_retorna_floats():
    result = rescale_to_unit([1, 2, 3])
    assert result == [0.0, 0.5, 1.0]
    assert all(isinstance(x, float) for x in result)
