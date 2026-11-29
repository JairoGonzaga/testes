import pytest
from alvo import get_positive


# R1 — Retorna apenas os números positivos da lista, preservando a ordem.


def test_r1_exemplo_da_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_da_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_somente_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_somente_positivos_retorna_todos():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_zero_nao_e_incluido():
    assert get_positive([0]) == []


def test_r1_zero_entre_positivos_e_excluido():
    assert get_positive([1, 0, 2]) == [1, 2]


def test_r1_limite_menos_um_excluido():
    assert get_positive([-1]) == []


def test_r1_limite_um_incluido():
    assert get_positive([1]) == [1]


def test_r1_limite_zero_negativo_e_positivo_juntos():
    assert get_positive([-1, 0, 1]) == [1]


def test_r1_preserva_ordem_original():
    assert get_positive([3, -1, 2, -5, 1]) == [3, 2, 1]


def test_r1_preserva_duplicatas():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_positivos_de_ponto_flutuante():
    assert get_positive([0.5, -0.5, 1.5, 0.0]) == [0.5, 1.5]


def test_r1_menor_positivo_float_incluido():
    assert get_positive([1e-300, -1e-300]) == [1e-300]


def test_r1_inteiros_grandes():
    assert get_positive([10**18, -10**18]) == [10**18]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -3, 4]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada


def test_r1_tipo_de_retorno_e_list():
    assert isinstance(get_positive([1, -1]), list)


def test_r1_elementos_nao_numericos_sao_comparados_com_zero():
    with pytest.raises(TypeError):
        get_positive(["a", "b"])


def test_r1_none_na_lista_levanta_erro():
    with pytest.raises(TypeError):
        get_positive([1, None, 2])


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        get_positive(None)


def test_r1_booleanos_sao_tratados_como_inteiros():
    assert get_positive([True, False, True]) == [True, True]
