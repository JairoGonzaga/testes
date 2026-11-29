import pytest

from alvo import unique


# R1: retorna os elementos únicos da lista, em ordem crescente

def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_lista_com_um_elemento():
    assert unique([7]) == [7]


def test_r1_todos_elementos_iguais_retorna_um_elemento():
    assert unique([4, 4, 4, 4]) == [4]


def test_r1_sem_duplicatas_apenas_ordena():
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_ordem_decrescente_resulta_em_crescente():
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_resultado_e_ordenado_crescentemente():
    resultado = unique([10, -1, 5, 3, -1, 10])
    assert resultado == sorted(resultado)


def test_r1_resultado_nao_contem_duplicatas():
    resultado = unique([2, 2, 1, 1, 3, 3, 3])
    assert len(resultado) == len(set(resultado))


def test_r1_retorna_lista_do_tipo_list():
    assert isinstance(unique([3, 1, 3]), list)


# Valores-limite numéricos (zero, negativos, inteiros grandes)

def test_r1_inclui_zero():
    assert unique([0, 0, 1]) == [0, 1]


def test_r1_numeros_negativos_ordenados_corretamente():
    assert unique([-3, -1, -3, -2]) == [-3, -2, -1]


def test_r1_mistura_negativos_zero_e_positivos():
    assert unique([1, -1, 0, 1, -1, 0]) == [-1, 0, 1]


def test_r1_inteiros_grandes():
    assert unique([10**12, 10**12 + 1, 10**12]) == [10**12, 10**12 + 1]


def test_r1_ordenacao_lexicografica_nao_se_aplica_a_inteiros():
    # 10 deve vir depois de 9 (ordem numérica, não lexicográfica)
    assert unique([10, 9, 100]) == [9, 10, 100]


# Tipos não inteiros que são hashable e comparáveis

def test_r1_floats_unicos_ordenados():
    assert unique([2.5, 1.0, 2.5, 0.5]) == [0.5, 1.0, 2.5]


def test_r1_strings_unicas_ordenadas_lexicograficamente():
    assert unique(["b", "a", "b", "c"]) == ["a", "b", "c"]


def test_r1_strings_maiusculas_antes_de_minusculas():
    assert unique(["b", "B", "a"]) == ["B", "a", "b"]


def test_r1_tuplas_hashable_ordenadas():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True == 1 e False == 0 em Python: set os funde e a ordenação segue
    assert unique([True, False, 1, 0]) == [False, True]


# Entradas inválidas

def test_r1_elemento_nao_hashable_levanta_typeerror():
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])


def test_r1_elementos_nao_comparaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        unique([1, "a"])


def test_r1_none_na_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(5)


def test_r1_nao_modifica_lista_original():
    entrada = [3, 1, 3]
    unique(entrada)
    assert entrada == [3, 1, 3]
