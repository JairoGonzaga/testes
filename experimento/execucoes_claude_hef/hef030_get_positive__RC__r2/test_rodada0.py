import pytest

from alvo import get_positive


# R1 — Retornar apenas os números positivos da lista, preservando a ordem.


def test_r1_exemplo_da_docstring_primeiro():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_da_docstring_segundo():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_somente_positivos_retorna_todos_na_mesma_ordem():
    assert get_positive([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_somente_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_zero_nao_e_incluido():
    # Limite: 0 não é estritamente maior que 0.
    assert get_positive([0]) == []


def test_r1_zeros_misturados_sao_removidos():
    assert get_positive([0, 1, 0, 2, 0]) == [1, 2]


def test_r1_limite_menos_um_nao_e_incluido():
    assert get_positive([-1]) == []


def test_r1_limite_mais_um_e_incluido():
    # Limite: menor valor positivo inteiro.
    assert get_positive([1]) == [1]


def test_r1_menor_positivo_fracionario_e_incluido():
    assert get_positive([0.0001, -0.0001]) == [0.0001]


def test_r1_menor_negativo_fracionario_nao_e_incluido():
    assert get_positive([-0.0001]) == []


def test_r1_floats_positivos_e_negativos():
    assert get_positive([1.5, -2.5, 0.0, 3.25]) == [1.5, 3.25]


def test_r1_preserva_ordem_original():
    assert get_positive([3, 1, 2]) == [3, 1, 2]


def test_r1_preserva_duplicatas():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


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


def test_r1_inteiro_grande_positivo():
    assert get_positive([10**18, -10**18]) == [10**18]


def test_r1_lista_com_um_elemento_positivo():
    assert get_positive([7]) == [7]


def test_r1_lista_com_um_elemento_negativo():
    assert get_positive([-7]) == []


def test_r1_tupla_de_entrada_e_iterada():
    # O código aceita qualquer iterável com comparação > 0.
    assert get_positive((4, -4, 5)) == [4, 5]


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        get_positive(None)


def test_r1_elemento_nao_comparavel_levanta_typeerror():
    with pytest.raises(TypeError):
        get_positive([1, "a", 2])
