import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 - Retorna elementos comuns únicos e ordenados das duas listas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorna_lista_ordenada_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_no_resultado():
    assert common([2, 2, 2, 3, 3], [3, 3, 2, 2]) == [2, 3]


def test_r1_duplicatas_em_apenas_uma_lista_nao_repetem():
    assert common([7, 7, 7], [7]) == [7]


# ---------------------------------------------------------------------------
# R1 - Caminhos do laço duplo e da comparação de igualdade (if e1 == e2)
# ---------------------------------------------------------------------------

def test_r1_sem_elementos_em_comum_retorna_lista_vazia():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_listas_identicas_retornam_todos_os_elementos_unicos_ordenados():
    assert common([3, 1, 2], [1, 2, 3]) == [1, 2, 3]


def test_r1_uma_lista_contida_na_outra():
    assert common([1, 2, 3, 4, 5], [2, 4]) == [2, 4]


def test_r1_ordem_de_entrada_nao_altera_resultado():
    assert common([2, 4], [1, 2, 3, 4, 5]) == [2, 4]


def test_r1_elemento_unico_em_comum():
    assert common([10, 20, 30], [30]) == [30]


def test_r1_elemento_presente_em_l1_mas_ausente_em_l2_nao_entra():
    assert common([1, 2], [2, 3]) == [2]


def test_r1_elemento_presente_em_l2_mas_ausente_em_l1_nao_entra():
    assert common([2, 3], [1, 2]) == [2]


# ---------------------------------------------------------------------------
# R1 - Valores-limite: listas vazias
# ---------------------------------------------------------------------------

def test_r1_primeira_lista_vazia_retorna_lista_vazia():
    assert common([], [1, 2, 3]) == []


def test_r1_segunda_lista_vazia_retorna_lista_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_listas_vazias_retornam_lista_vazia():
    assert common([], []) == []


# ---------------------------------------------------------------------------
# R1 - Valores-limite: tamanhos mínimos e elemento único
# ---------------------------------------------------------------------------

def test_r1_listas_com_um_elemento_iguais():
    assert common([5], [5]) == [5]


def test_r1_listas_com_um_elemento_diferentes():
    assert common([5], [6]) == []


# ---------------------------------------------------------------------------
# R1 - Tipos de elementos: inteiros negativos, zero, floats, strings, mistos
# ---------------------------------------------------------------------------

def test_r1_inteiros_negativos_e_zero():
    assert common([-3, -1, 0, 2], [0, -3, 5]) == [-3, 0]


def test_r1_floats_comparados_por_igualdade():
    assert common([1.5, 2.5, 3.0], [3.0, 1.5]) == [1.5, 3.0]


def test_r1_strings_ordenadas_lexicograficamente():
    assert common(["banana", "maca", "abacaxi"], ["maca", "abacaxi"]) == ["abacaxi", "maca"]


def test_r1_zero_e_falso_sao_considerados_iguais_pelo_operador_igualdade():
    # Comportamento atual: 0 == False é True em Python, logo ambos entram no conjunto
    # (o conjunto mantém o primeiro objeto inserido).
    assert common([0], [False]) == [0]


def test_r1_um_e_true_sao_considerados_iguais():
    assert common([1], [True]) == [1]


def test_r1_inteiro_e_float_equivalentes_sao_comuns():
    assert common([2], [2.0]) == [2]


def test_r1_tuplas_como_elementos_sao_hasheaveis_e_ordenadas():
    assert common([(1, 2), (0, 5)], [(0, 5), (9, 9)]) == [(0, 5)]


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / não tratadas explicitamente
# ---------------------------------------------------------------------------

def test_r1_elemento_nao_hasheavel_em_l1_gera_type_error():
    # Como a implementação usa set(), elementos não hasheáveis (ex.: list) geram TypeError
    with pytest.raises(TypeError):
        common([[1, 2]], [[1, 2]])


def test_r1_tipos_incomparaveis_ordenacao_gera_type_error():
    # Elementos mistos sem ordenação mutuamente comparável (ex.: str e int) falham no sorted
    with pytest.raises(TypeError):
        common([1, "a"], [1, "a"])


def test_r1_none_como_elemento_comum_falha_na_ordenacao():
    with pytest.raises(TypeError):
        common([None, 1], [None, 1])


def test_r1_entrada_nao_iteravel_none_gera_type_error():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_segunda_entrada_nao_iteravel_gera_type_error():
    with pytest.raises(TypeError):
        common([1, 2], 5)


# ---------------------------------------------------------------------------
# R1 - Retorno: tipo e estrutura
# ---------------------------------------------------------------------------

def test_r1_retorno_e_do_tipo_lista():
    resultado = common([1, 2], [2, 3])
    assert isinstance(resultado, list)


def test_r1_nao_modifica_listas_de_entrada():
    l1 = [3, 1, 2, 2]
    l2 = [2, 3, 3]
    l1_copia = list(l1)
    l2_copia = list(l2)
    common(l1, l2)
    assert l1 == l1_copia
    assert l2 == l2_copia


def test_r1_resultado_nao_contem_duplicatas_mesmo_com_muitas_repeticoes():
    resultado = common([4] * 50, [4] * 50)
    assert resultado == [4]
