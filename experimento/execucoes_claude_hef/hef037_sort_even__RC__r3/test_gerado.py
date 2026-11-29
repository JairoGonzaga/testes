import pytest
from alvo import sort_even


# R1 — Índices ímpares são preservados; índices pares são ordenados entre si.

def test_r1_docstring_exemplo_lista_impar():
    # Exemplo 1 da docstring: [1, 2, 3] -> [1, 2, 3]
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_lista_par():
    # Exemplo 2 da docstring: [5, 6, 3, 4] -> [3, 6, 5, 4]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_lista_vazia():
    # Caminho: laço não executa, len(evens) == len(odds) == 0, sem append
    assert sort_even([]) == []


def test_r1_um_elemento():
    # evens = [x], odds = []; len(evens) > len(odds) -> append do último par
    assert sort_even([7]) == [7]


def test_r1_dois_elementos_ordenados():
    # evens = [a], odds = [b]; laço executa uma vez, sem append extra
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_invertidos():
    # Par e ímpar não são trocados; apenas posições pares são ordenadas
    assert sort_even([2, 1]) == [2, 1]


def test_r1_tres_elementos_pares_desordenados():
    # evens = [3, 5], odds = [4]; ordenação de evens e append final
    assert sort_even([5, 4, 3]) == [3, 4, 5]


def test_r1_quatro_elementos_pares_desordenados():
    # evens = [9, 1], odds = [8, 7]; laço emparelha dois a dois
    assert sort_even([9, 8, 1, 7]) == [1, 8, 9, 7]


def test_r1_cinco_elementos_ramo_evens_maior():
    # evens = [5, 1, 3], odds = [2, 4]; len(evens) > len(odds) -> append
    assert sort_even([5, 2, 1, 4, 3]) == [1, 2, 3, 4, 5]


def test_r1_seis_elementos_ramo_iguais():
    # evens = [6, 2, 4], odds = [5, 3, 1]; len iguais -> sem append extra
    assert sort_even([6, 5, 2, 3, 4, 1]) == [2, 5, 4, 3, 6, 1]


def test_r1_elementos_repetidos_pares():
    # Ordenação estável em valores repetidos nas posições pares
    assert sort_even([3, 0, 1, 0, 3, 0]) == [1, 0, 3, 0, 3, 0]


def test_r1_elementos_repetidos_todos_iguais():
    assert sort_even([4, 4, 4, 4, 4]) == [4, 4, 4, 4, 4]


def test_r1_valores_negativos():
    assert sort_even([-1, -2, -5, -3]) == [-5, -2, -1, -3]


def test_r1_valores_zero():
    assert sort_even([0, 0, 0]) == [0, 0, 0]


def test_r1_ja_ordenado_pares_permanece():
    assert sort_even([1, 9, 2, 8, 3]) == [1, 9, 2, 8, 3]


def test_r1_ordem_decrescente_pares():
    assert sort_even([4, 1, 3, 2, 2, 3]) == [2, 1, 3, 2, 4, 3]


def test_r1_comprimento_preservado():
    entrada = [10, 3, 7, 1, 2, 8, 5]
    assert len(sort_even(entrada)) == len(entrada)


def test_r1_multiset_preservado():
    entrada = [10, 3, 7, 1, 2, 8, 5]
    assert sorted(sort_even(entrada)) == sorted(entrada)


def test_r1_nao_modifica_lista_original():
    # O código atual usa fatiamento (cópia), então a entrada permanece intacta
    entrada = [5, 6, 3, 4]
    copia = list(entrada)
    sort_even(entrada)
    assert entrada == copia


def test_r1_retorna_lista_nova():
    entrada = [1, 2, 3]
    assert sort_even(entrada) is not entrada


def test_r1_tipo_retorno_lista():
    assert isinstance(sort_even([3, 1, 2]), list)


def test_r1_strings_nos_pares_ordenadas_lexicograficamente():
    assert sort_even(["c", "x", "a", "y", "b"]) == ["a", "x", "b", "y", "c"]


def test_r1_floats_nos_pares():
    assert sort_even([2.5, 1.0, 0.5, 3.0]) == [0.5, 1.0, 2.5, 3.0]


# Entradas inválidas / tipos incompatíveis: o código atual não valida,
# então o comportamento observado é fixado.

def test_r1_entrada_nao_lista_tupla_levanta_erro_na_ordenacao():
    # Tupla não tem .sort(): fatiamento devolve tupla e .sort() falha
    with pytest.raises(AttributeError):
        sort_even((3, 1, 2))


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_elementos_incomparaveis_levantam_erro():
    # Ordenar evens com tipos misturados gera TypeError
    with pytest.raises(TypeError):
        sort_even([1, 0, "a", 0])
