import pytest
from alvo import get_positive


# R1: retorna apenas os números positivos da lista, preservando a ordem e os duplicados.

def test_r1_exemplo_da_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_da_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_todos_positivos_retorna_copia_identica():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_todos_negativos_retorna_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_apenas_zero_retorna_lista_vazia():
    # Limite: 0 não é estritamente positivo (e > 0 é falso).
    assert get_positive([0]) == []


def test_r1_zero_e_excluido_entre_positivos():
    assert get_positive([0, 1, 0, 2, 0]) == [1, 2]


def test_r1_limite_inferior_menos_um_excluido():
    assert get_positive([-1]) == []


def test_r1_limite_superior_um_incluido():
    # Limite: menor inteiro positivo deve ser incluído.
    assert get_positive([1]) == [1]


def test_r1_menor_positivo_flutuante_incluido():
    assert get_positive([0.0001, -0.0001]) == [0.0001]


def test_r1_negativo_flutuante_excluido():
    assert get_positive([-0.5, 0.5]) == [0.5]


def test_r1_zero_flutuante_excluido():
    assert get_positive([0.0, -0.0]) == []


def test_r1_preserva_ordem_original():
    assert get_positive([3, 1, 2]) == [3, 1, 2]


def test_r1_preserva_duplicados():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -3, 4]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada


def test_r1_tipos_mistos_numericos():
    # Inteiros e flutuantes positivos são incluídos; negativos e zeros são excluídos.
    assert get_positive([1, 2.5, -3.0, 0, 4.0]) == [1, 2.5, 4.0]


def test_r1_booleanos_seguem_comparacao_numerica():
    # True == 1 > 0 é incluído; False == 0 não é positivo.
    assert get_positive([True, False]) == [True]


def test_r1_lista_com_um_elemento_negativo():
    assert get_positive([-100]) == []


def test_r1_lista_com_um_elemento_positivo_grande():
    assert get_positive([10**12]) == [10**12]


def test_r1_resultado_do_tipo_lista():
    assert isinstance(get_positive([1, -1]), list)


def test_r1_entrada_nao_lista_levanta_erro_em_iteracao():
    # Entrada inválida: inteiro não é iterável, o código levanta TypeError.
    with pytest.raises(TypeError):
        get_positive(5)


def test_r1_elemento_nao_comparavel_levanta_erro():
    # Entrada inválida: None não pode ser comparado com 0 em Python 3.
    with pytest.raises(TypeError):
        get_positive([1, None, 2])


def test_r1_elemento_string_levanta_erro():
    # Entrada inválida: str não pode ser comparada com int.
    with pytest.raises(TypeError):
        get_positive([1, "a", 2])


def test_r1_tupla_de_entrada_retorna_lista():
    assert get_positive((1, -2, 3)) == [1, 3]


def test_r1_string_iterada_caractere_a_caractere_levanta_erro():
    # Entrada inválida: caracteres não são comparáveis com 0.
    with pytest.raises(TypeError):
        get_positive("abc")
