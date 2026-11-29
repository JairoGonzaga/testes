import pytest
from alvo import sort_even


# R1 — Índices ímpares permanecem idênticos; índices pares são ordenados.

def test_r1_docstring_exemplo_1():
    # Exemplo da docstring: lista de tamanho ímpar
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2():
    # Exemplo da docstring: lista de tamanho par
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


# R1 — Caminho: lista vazia (laço não executa, sem elemento extra)

def test_r1_lista_vazia():
    assert sort_even([]) == []


# R1 — Caminho: um único elemento (evens tem 1, odds vazio -> append do último par)

def test_r1_um_elemento():
    assert sort_even([7]) == [7]


# R1 — Caminho: dois elementos (len(evens) == len(odds), sem append extra)

def test_r1_dois_elementos_ordenados():
    assert sort_even([1, 2]) == [1, 2]


def test_r1_dois_elementos_invertidos():
    # Apenas o índice par é reordenado; com um único par não há troca
    assert sort_even([2, 1]) == [2, 1]


# R1 — Caminho: len(evens) == len(odds) (lista de tamanho par, laço cobre tudo)

def test_r1_tamanho_par_sem_append_extra():
    assert sort_even([4, 3, 2, 1]) == [2, 3, 4, 1]


# R1 — Caminho: len(evens) > len(odds) (tamanho ímpar, append do último par)

def test_r1_tamanho_impar_append_ultimo_par():
    assert sort_even([9, 8, 7]) == [7, 8, 9]


def test_r1_tamanho_impar_cinco_elementos():
    assert sort_even([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


# R1 — Valores-limite de ordenação dos pares

def test_r1_pares_ja_ordenados_permanecem():
    assert sort_even([1, 10, 2, 20, 3, 30]) == [1, 10, 2, 20, 3, 30]


def test_r1_pares_em_ordem_reversa():
    assert sort_even([6, 0, 5, 0, 4, 0]) == [4, 0, 5, 0, 6, 0]


def test_r1_pares_com_duplicados():
    assert sort_even([3, 1, 3, 2, 1, 3]) == [1, 1, 3, 2, 3, 3]


# R1 — Índices ímpares nunca são alterados (mesmo com valores que seriam reordenados)

def test_r1_impares_preservados_com_valores_grandes():
    entrada = [100, 1, 50, 999, 0, -5]
    esperado = [0, 1, 50, 999, 100, -5]
    assert sort_even(entrada) == esperado


def test_r1_impares_nao_sao_ordenados():
    entrada = [1, 9, 2, 8, 3, 7, 4, 6]
    esperado = [1, 9, 2, 8, 3, 7, 4, 6]
    assert sort_even(entrada) == esperado


# R1 — Valores negativos e zero

def test_r1_valores_negativos_nos_pares():
    assert sort_even([0, 5, -3, 6, -10, 7]) == [-10, 5, -3, 6, 0, 7]


def test_r1_zeros():
    assert sort_even([0, 0, 0, 0]) == [0, 0, 0, 0]


# R1 — Tipos de elementos (comportamento atual com strings)

def test_r1_strings():
    assert sort_even(["c", "b", "a", "d"]) == ["a", "b", "c", "d"]


# R1 — Entrada não é mutada no caso em que a lista é copiada via slice

def test_r1_entrada_nao_mutada():
    entrada = [5, 6, 3, 4]
    sort_even(entrada)
    assert entrada == [5, 6, 3, 4]


# R1 — Retorno é uma nova lista

def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = sort_even(entrada)
    assert resultado is not entrada


# R1 — Entradas inválidas: não-lista (comportamento atual levanta TypeError/AttributeError
# ao usar slice/sort em tipos que não suportam; tupla não possui .sort())

def test_r1_entrada_tupla_levanta_erro():
    with pytest.raises(AttributeError):
        sort_even((3, 2, 1))


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        sort_even(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        sort_even(5)


# R1 — Tipos mistos não comparáveis nos pares levantam TypeError no sort

def test_r1_pares_tipos_mistos_levanta_erro():
    with pytest.raises(TypeError):
        sort_even([1, 2, "a", 4])
