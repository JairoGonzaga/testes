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


def test_r1_somente_positivos_retorna_mesma_sequencia():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_zero_nao_e_incluido():
    assert get_positive([0]) == []


def test_r1_zero_entre_positivos_e_excluido():
    assert get_positive([1, 0, 2]) == [1, 2]


def test_r1_limite_menos_um_excluido():
    assert get_positive([-1]) == []


def test_r1_limite_um_incluido():
    assert get_positive([1]) == [1]


def test_r1_limite_menos_epsilon_excluido():
    assert get_positive([-0.0001]) == []


def test_r1_limite_mais_epsilon_incluido():
    assert get_positive([0.0001]) == [0.0001]


def test_r1_zero_float_excluido():
    assert get_positive([0.0, -0.0]) == []


def test_r1_floats_positivos_e_negativos():
    assert get_positive([1.5, -2.5, 3.25, -0.1]) == [1.5, 3.25]


def test_r1_preserva_duplicatas():
    assert get_positive([3, -3, 3, 3]) == [3, 3, 3]


def test_r1_preserva_ordem_original():
    assert get_positive([9, 1, 5, -2, 3]) == [9, 1, 5, 3]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -4, 5]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada


def test_r1_tipo_de_retorno_e_list():
    assert isinstance(get_positive([1, -1]), list)


def test_r1_inteiros_grandes():
    assert get_positive([10**18, -10**18]) == [10**18]


def test_r1_elementos_nao_numericos_em_string_geram_erro():
    with pytest.raises(TypeError):
        get_positive(["a", "b"])


def test_r1_none_na_lista_gera_erro():
    with pytest.raises(TypeError):
        get_positive([1, None, 2])


def test_r1_entrada_none_gera_erro():
    with pytest.raises(TypeError):
        get_positive(None)


def test_r1_entrada_inteiro_gera_erro():
    with pytest.raises(TypeError):
        get_positive(5)
