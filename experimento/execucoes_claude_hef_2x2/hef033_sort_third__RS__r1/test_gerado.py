import pytest
from alvo import sort_third


# R1: indices divisíveis por 3 são ordenados entre si; os demais permanecem iguais.

def test_r1_docstring_exemplo_1():
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_docstring_exemplo_2():
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento():
    assert sort_third([7]) == [7]


def test_r1_dois_elementos_nao_sao_reordenados_no_indice_1():
    # índice 0 é divisível por 3; índice 1 não.
    assert sort_third([9, 4]) == [9, 4]


def test_r1_tres_elementos_ordenados_no_indice_0_apenas():
    # só o índice 0 é divisível por 3 nesta lista.
    assert sort_third([3, 1, 2]) == [3, 1, 2]


def test_r1_indices_divisiveis_por_3_sao_ordenados_entre_si():
    # índices 0, 3 -> valores 4, 1 -> ordenados: 1, 4
    assert sort_third([4, 2, 5, 1, 6]) == [1, 2, 5, 4, 6]


def test_r1_indices_nao_divisiveis_por_3_permanecem_inalterados():
    entrada = [10, 20, 30, 40, 50, 60, 70, 80]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i]


def test_r1_indices_divisiveis_por_3_contem_mesmos_valores_ordenados():
    entrada = [8, 1, 2, 7, 3, 4, 6, 5, 0]
    saida = sort_third(entrada)
    assert saida[::3] == sorted(entrada[::3])


def test_r1_ordem_ja_correta_nos_divisiveis_por_3_nao_muda():
    entrada = [1, 9, 9, 2, 9, 9, 3]
    assert sort_third(entrada) == [1, 9, 9, 2, 9, 9, 3]


def test_r1_valores_repetidos_nos_divisiveis_por_3():
    entrada = [5, 0, 0, 5, 0, 0, 5]
    assert sort_third(entrada) == [5, 0, 0, 5, 0, 0, 5]


def test_r1_valores_negativos():
    entrada = [-1, 5, 2, -3, 4, 0]
    # índices 0, 3 -> -1, -3 -> ordenados: -3, -1
    assert sort_third(entrada) == [-3, 5, 2, -1, 4, 0]


def test_r1_valores_float_misturados_com_int():
    entrada = [2.5, 1, 0, 1.5, 3, 4]
    # índices 0, 3 -> 2.5, 1.5 -> ordenados: 1.5, 2.5
    assert sort_third(entrada) == [1.5, 1, 0, 2.5, 3, 4]


def test_r1_strings_em_indices_divisiveis_por_3():
    entrada = ["c", "x", "y", "a", "z", "w", "b"]
    # índices 0, 3, 6 -> "c", "a", "b" -> ordenados: "a", "b", "c"
    assert sort_third(entrada) == ["a", "x", "y", "b", "z", "w", "c"]


def test_r1_limite_comprimento_que_e_multiplo_de_3():
    entrada = [3, 1, 2, 6, 4, 5]
    # índices 0, 3 -> 3, 6 -> ordenados: 3, 6 (já ordenados)
    assert sort_third(entrada) == [3, 1, 2, 6, 4, 5]


def test_r1_limite_comprimento_nao_multiplo_de_3():
    entrada = [3, 1, 2, 6, 4]
    # índices 0, 3 -> 3, 6 -> já ordenados
    assert sort_third(entrada) == [3, 1, 2, 6, 4]


def test_r1_ultimo_indice_divisivel_por_3_e_incluido():
    entrada = [9, 1, 1, 8, 1, 1, 7]
    # índices 0, 3, 6 -> 9, 8, 7 -> ordenados: 7, 8, 9
    assert sort_third(entrada) == [7, 1, 1, 8, 1, 1, 9]


# R1 (contrato): a entrada não é mutada; retorno é uma nova lista.

def test_r1_entrada_nao_e_mutada():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_instancia_de_lista():
    entrada = [1, 2, 3]
    saida = sort_third(entrada)
    assert saida is not entrada
    assert isinstance(saida, list)


def test_r1_aceita_tupla_e_retorna_lista():
    assert sort_third((5, 6, 3, 4, 8, 9, 2)) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_aceita_iteravel_nao_lista_convertido_para_lista():
    assert sort_third(range(6)) == [0, 1, 2, 3, 4, 5]


# Entradas inválidas: comportamento atual.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_entrada_int_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third(5)


def test_r1_lista_com_tipos_incomparaveis_levanta_type_error():
    with pytest.raises(TypeError):
        sort_third([1, "a", 3])
