import pytest
from alvo import sort_third


# R1 — Índices não divisíveis por 3 permanecem idênticos; índices divisíveis por 3
# recebem os valores de l[::3] ordenados.


def test_r1_exemplo_docstring_sem_reordenacao():
    # Exemplo 1 da docstring: nada muda quando os valores de índice 0, 3 já estão ordenados
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_com_reordenacao():
    # Exemplo 2 da docstring
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento():
    assert sort_third([7]) == [7]


def test_r1_dois_elementos_nao_sao_alterados():
    # Só o índice 0 é divisível por 3; com 2 elementos não há reordenação
    assert sort_third([9, 1]) == [9, 1]


def test_r1_tres_elementos_ja_ordenados_no_grupo():
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_tres_elementos_grupo_desordenado():
    # Único elemento do grupo (índice 0) — ordenar não altera
    assert sort_third([1, 5, 4]) == [1, 5, 4]


def test_r1_limite_quatro_elementos_grupo_0_3():
    # Índices 0 e 3 formam o grupo; devem ser ordenados entre si
    assert sort_third([4, 1, 2, 3]) == [3, 1, 2, 4]


def test_r1_limite_quatro_elementos_grupo_ja_ordenado():
    assert sort_third([1, 1, 2, 3]) == [1, 1, 2, 3]


def test_r1_indice_nao_divisivel_sempre_preservado():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    saida = sort_third(entrada)
    for i, v in enumerate(entrada):
        if i % 3 != 0:
            assert saida[i] == v


def test_r1_grupo_divisivel_por_3_ordenado_e_permutacao():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    saida = sort_third(entrada)
    assert saida[::3] == sorted(entrada[::3])
    assert sorted(saida) == sorted(entrada)


def test_r1_valores_repetidos_no_grupo():
    assert sort_third([2, 0, 0, 2, 0, 0, 2]) == [2, 0, 0, 2, 0, 0, 2]


def test_r1_valores_negativos_e_zero():
    assert sort_third([0, -1, -2, -3, -4, -5, 0]) == [-5, -1, -2, -3, -4, 0, 0]


def test_r1_valores_float_misturados_com_int():
    assert sort_third([3.5, 1, 2, 0.5, 4, 5]) == [0.5, 1, 2, 3.5, 4, 5]


def test_r1_strings_sao_ordenadas_lexicograficamente_no_grupo():
    assert sort_third(["c", "x", "y", "a", "z", "w"]) == ["a", "x", "y", "c", "z", "w"]


def test_r1_nao_modifica_lista_original():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    assert sort_third(entrada) is not entrada


def test_r1_aceita_tupla_e_retorna_lista():
    # list(l) converte qualquer iterável sequencial
    assert sort_third((5, 6, 3, 4, 8, 9, 2)) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_aceita_range_e_retorna_lista():
    assert sort_third(range(6)) == [0, 1, 2, 3, 4, 5]


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        sort_third(5)


def test_r1_elementos_incomparaveis_levanta_typeerror():
    # sorted() de tipos mistos sem ordenação mútua falha
    with pytest.raises(TypeError):
        sort_third([1, "a", 2, "b"])


def test_r1_string_como_iteravel_produz_lista_de_caracteres_ordenados_no_grupo():
    assert sort_third("abcdefg") == ["a", "b", "c", "d", "e", "f", "g"]
