import pytest
from alvo import sort_third


# R1 — Índices divisíveis por 3 recebem os valores de l ordenados entre si;
# os demais índices permanecem idênticos a l.


def test_r1_exemplo_docstring_lista_curta():
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_lista_de_sete_elementos():
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_third([]) == []


def test_r1_um_elemento_permanece_igual():
    assert sort_third([7]) == [7]


def test_r1_dois_elementos_nao_sao_alterados():
    # Índices divisíveis por 3 nesta faixa: apenas o índice 0.
    assert sort_third([9, 1]) == [9, 1]


def test_r1_tres_elementos_ordena_somente_indice_zero():
    # Apenas o índice 0 é divisível por 3 (índice 3 não existe).
    assert sort_third([3, 2, 1]) == [3, 2, 1]


def test_r1_tres_elementos_com_primeiro_maior_nao_troca():
    assert sort_third([2, 1, 3]) == [2, 1, 3]


def test_r1_quatro_elementos_ordena_indices_0_e_3():
    # Índices 0 e 3: valores [4, 2] viram [2, 4].
    assert sort_third([4, 1, 3, 2]) == [2, 1, 3, 4]


def test_r1_quatro_elementos_ja_ordenados_nao_mudam():
    assert sort_third([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_seis_elementos_ordena_indices_0_3():
    assert sort_third([6, 5, 4, 3, 2, 1]) == [3, 5, 4, 6, 2, 1]


def test_r1_indices_nao_divisiveis_por_3_permanecem_inalterados():
    entrada = [10, 20, 30, 40, 50, 60, 70, 80]
    resultado = sort_third(entrada)
    for i in range(len(entrada)):
        if i % 3 != 0:
            assert resultado[i] == entrada[i]


def test_r1_indices_divisiveis_por_3_contem_mesmos_valores_ordenados():
    entrada = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    resultado = sort_third(entrada)
    assert [resultado[i] for i in range(0, len(entrada), 3)] == sorted(
        entrada[i] for i in range(0, len(entrada), 3)
    )


def test_r1_valores_repetidos_nos_indices_divisiveis_por_3():
    assert sort_third([3, 1, 2, 3, 1, 2]) == [3, 1, 2, 3, 1, 2]


def test_r1_valores_repetidos_ordenados_nos_indices_divisiveis():
    assert sort_third([2, 9, 9, 1, 9, 9, 0]) == [0, 9, 9, 1, 9, 9, 2]








def test_r1_entrada_nao_e_modificada_in_place():
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_o_mesmo_objeto():
    entrada = [1, 2, 3]
    resultado = sort_third(entrada)
    assert resultado is not entrada


def test_r1_tupla_de_entrada_retorna_lista():
    assert sort_third((5, 6, 3, 4, 8, 9, 2)) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_tipo_de_retorno_e_list():
    assert isinstance(sort_third((1, 2, 3)), list)


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        sort_third(None)


def test_r1_entrada_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        sort_third(5)
