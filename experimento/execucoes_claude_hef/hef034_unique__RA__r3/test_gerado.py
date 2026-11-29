import pytest
from alvo import unique


# R1 - Retorna elementos únicos ordenados (exemplo da docstring)

def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_retorna_lista_ordenada_sem_duplicatas():
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_remove_duplicatas_consecutivas():
    assert unique([1, 1, 2, 2, 3, 3]) == [1, 2, 3]


def test_r1_remove_duplicatas_nao_consecutivas():
    assert unique([4, 1, 4, 2, 1, 4]) == [1, 2, 4]


def test_r1_ordena_em_ordem_crescente():
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_ordena_ja_ordenada_sem_alterar():
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_ordena_ordem_inversa():
    assert unique([4, 3, 2, 1]) == [1, 2, 3, 4]


# R1 - Valores-limite e casos especiais

def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_um_unico_elemento():
    assert unique([42]) == [42]


def test_r1_todos_elementos_iguais_retorna_um():
    assert unique([7, 7, 7, 7]) == [7]


def test_r1_sem_duplicatas_mantem_todos():
    assert unique([10, 20, 30]) == [10, 20, 30]


def test_r1_zero_e_negativos():
    assert unique([0, -1, -1, 0, 1]) == [-1, 0, 1]


def test_r1_numeros_negativos_ordenados():
    assert unique([-5, -10, -1, -5]) == [-10, -5, -1]


def test_r1_elementos_grandes():
    assert unique([10**12, 1, 10**12]) == [1, 10**12]


def test_r1_floats_com_duplicatas():
    assert unique([2.5, 1.5, 2.5, 0.0]) == [0.0, 1.5, 2.5]


def test_r1_int_e_float_iguais_sao_deduplicados():
    # set trata 1 e 1.0 como o mesmo elemento; o resultado mantém o primeiro encontrado no set
    resultado = unique([1, 1.0, 2])
    assert len(resultado) == 2
    assert resultado[1] == 2


def test_r1_booleanos_tratados_como_inteiros():
    assert unique([True, False, True, False]) == [False, True]


def test_r1_strings_ordenadas_lexicograficamente():
    assert unique(["b", "a", "c", "a"]) == ["a", "b", "c"]


def test_r1_strings_maiusculas_antes_de_minusculas():
    assert unique(["b", "B", "a"]) == ["B", "a", "b"]


def test_r1_tuplas_como_elementos():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


# R1 - Entradas inválidas (comportamento atual: erro propagado)

def test_r1_elementos_nao_comparaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        unique([1, "a"])


def test_r1_elementos_nao_hasheaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_inteiro_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(5)
