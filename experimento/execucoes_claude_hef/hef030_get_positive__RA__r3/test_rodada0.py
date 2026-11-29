import pytest
from alvo import get_positive


# R1: retorna apenas os números positivos da lista, preservando a ordem.

def test_r1_exemplo_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_todos_positivos_retorna_copia_completa():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_todos_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_zero_nao_e_incluido():
    # Limite: e > 0 exclui exatamente o zero
    assert get_positive([0]) == []


def test_r1_limite_menos_um_excluido_e_um_incluido():
    # Limite dos dois lados da comparação e > 0
    assert get_positive([-1, 0, 1]) == [1]


def test_r1_menor_positivo_float_incluido():
    assert get_positive([0.0001, -0.0001]) == [0.0001]


def test_r1_floats_positivos_e_negativos():
    assert get_positive([1.5, -2.5, 0.0, 3.25]) == [1.5, 3.25]


def test_r1_preserva_ordem_original_e_repeticoes():
    assert get_positive([3, -1, 3, 2, 3]) == [3, 3, 2, 3]


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = [-1, 2, -3, 4]
    original = list(entrada)
    resultado = get_positive(entrada)
    assert resultado == [2, 4]
    assert entrada == original
    assert resultado is not entrada


def test_r1_elementos_grandes_inteiros():
    assert get_positive([10**18, -10**18]) == [10**18]


def test_r1_tipo_de_retorno_e_lista():
    assert isinstance(get_positive([1, -1]), list)


def test_r1_tupla_como_entrada_iteravel():
    # O código itera sobre qualquer iterável; o retorno é sempre list
    assert get_positive((4, -4, 5)) == [4, 5]
    assert isinstance(get_positive((4, -4, 5)), list)


def test_r1_string_de_numeros_levanta_type_error():
    # Entrada inválida: comparar str com int levanta TypeError
    with pytest.raises(TypeError):
        get_positive(["1", "2"])


def test_r1_none_como_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive([1, None, 2])


def test_r1_entrada_none_levanta_type_error():
    # None não é iterável
    with pytest.raises(TypeError):
        get_positive(None)
