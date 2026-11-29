import pytest
from alvo import sort_third


# ---------------------------------------------------------------------------
# R1 — Posições com índice divisível por 3 são ordenadas entre si;
#      as demais posições permanecem inalteradas.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sem_reordenacao_quando_ja_ordenado():
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_com_reordenacao():
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_posicoes_nao_divisiveis_por_3_permanecem_iguais():
    entrada = [9, 1, 8, 7, 2, 6, 5, 4, 3]
    saida = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert saida[i] == entrada[i]


def test_r1_posicoes_divisiveis_por_3_sao_ordenadas_entre_si():
    entrada = [9, 1, 8, 7, 2, 6, 5, 4, 3]
    # índices 0,3,6 -> valores 9,7,5 -> ordenados 5,7,9
    assert sort_third(entrada) == [5, 1, 8, 7, 2, 6, 9, 4, 3]


def test_r1_nao_modifica_lista_original():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_instancia_de_lista():
    entrada = [1, 2, 3]
    saida = sort_third(entrada)
    assert saida is not entrada


# ---------------------------------------------------------------------------
# Caminhos e valores-limite (código: list(l), l[::3] = sorted(l[::3]), return)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento():
    assert sort_third([42]) == [42]


def test_r1_dois_elementos_apenas_indice_0_e_ordenado_isoladamente():
    assert sort_third([7, 3]) == [7, 3]


def test_r1_tres_elementos_ordena_apenas_indice_0():
    # só o índice 0 é divisível por 3 dentro de [0,1,2]
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_quatro_elementos_indices_0_e_3_ordenados():
    assert sort_third([4, 2, 3, 1]) == [1, 2, 3, 4]


def test_r1_quatro_elementos_indices_0_e_3_ja_ordenados():
    assert sort_third([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_limite_n_multiplo_de_3():
    entrada = [6, 5, 4, 3, 2, 1]
    # índices 0 e 3 -> valores 6,3 -> ordenados 3,6
    assert sort_third(entrada) == [3, 5, 4, 6, 2, 1]


def test_r1_limite_n_mod_3_igual_a_1():
    entrada = [6, 5, 4, 3, 2, 1, 0]
    # índices 0,3,6 -> 6,3,0 -> 0,3,6
    assert sort_third(entrada) == [0, 5, 4, 3, 2, 1, 6]


def test_r1_limite_n_mod_3_igual_a_2():
    entrada = [6, 5, 4, 3, 2, 1, 0, 9]
    # índices 0,3,6 -> 6,3,0 -> 0,3,6
    assert sort_third(entrada) == [0, 5, 4, 3, 2, 1, 6, 9]


def test_r1_valores_repetidos_nas_posicoes_divisiveis():
    entrada = [2, 0, 0, 2, 0, 0, 1]
    # índices 0,3,6 -> 2,2,1 -> 1,2,2
    assert sort_third(entrada) == [1, 0, 0, 2, 0, 0, 2]


def test_r1_valores_negativos_e_zero():
    entrada = [-1, 5, 0, -3, 2, 0, 4]
    # índices 0,3,6 -> -1,-3,4 -> -3,-1,4
    assert sort_third(entrada) == [-3, 5, 0, -1, 2, 0, 4]


def test_r1_valores_float_e_misturados():
    entrada = [3.5, 1, 2, 1.25, 4, 5, 0.5]
    # índices 0,3,6 -> 3.5,1.25,0.5 -> 0.5,1.25,3.5
    assert sort_third(entrada) == [0.5, 1, 2, 1.25, 4, 5, 3.5]


def test_r1_strings_sao_ordenadas_lexicograficamente_nas_posicoes_certas():
    entrada = ["c", "x", "y", "a", "z", "w", "b"]
    # índices 0,3,6 -> c,a,b -> a,b,c
    assert sort_third(entrada) == ["a", "x", "y", "b", "z", "w", "c"]


def test_r1_tupla_de_entrada_retorna_lista():
    saida = sort_third((5, 6, 3, 4, 8, 9, 2))
    assert saida == [2, 6, 3, 4, 8, 9, 5]
    assert isinstance(saida, list)


def test_r1_entrada_invalida_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_entrada_invalida_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        sort_third(10)


def test_r1_tipos_misturados_nas_posicoes_divisiveis_levanta_erro():
    # sorted() não compara int com str
    with pytest.raises(TypeError):
        sort_third([1, "a", 2, 3])
