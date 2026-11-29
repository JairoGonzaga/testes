import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 — Retorna elementos comuns únicos e ordenados das duas listas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorna_lista_ordenada_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_no_resultado():
    assert common([2, 2, 2, 3], [2, 2, 3, 3]) == [2, 3]


def test_r1_listas_sem_elementos_comuns_retornam_lista_vazia():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_primeira_lista_vazia_retorna_lista_vazia():
    assert common([], [1, 2, 3]) == []


def test_r1_segunda_lista_vazia_retorna_lista_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_listas_vazias_retornam_lista_vazia():
    assert common([], []) == []


def test_r1_listas_identicas_retornam_elementos_unicos_ordenados():
    assert common([3, 1, 2], [3, 1, 2]) == [1, 2, 3]


def test_r1_um_elemento_comum_unico():
    assert common([7], [7]) == [7]


def test_r1_elemento_presente_em_apenas_uma_lista_nao_aparece():
    assert common([1, 2, 99], [1, 2]) == [1, 2]


def test_r1_resultado_e_do_tipo_list():
    assert isinstance(common([1], [1]), list)


# ---------------------------------------------------------------------------
# R1 — Caminhos de comparação de igualdade (if e1 == e2)
# ---------------------------------------------------------------------------

def test_r1_comparacao_igual_adiciona_elemento():
    assert common([10], [10]) == [10]


def test_r1_comparacao_diferente_nao_adiciona_elemento():
    assert common([10], [11]) == []


def test_r1_valores_proximos_de_igualdade_nao_sao_confundidos():
    # diferença de 1 em ambos os lados do limite de igualdade
    assert common([5, 6], [4, 7]) == []


def test_r1_zero_e_comparado_corretamente():
    assert common([0, 1], [0, -1]) == [0]


def test_r1_negativos_e_comparados_corretamente():
    assert common([-3, -2, -1], [-1, 0, 1]) == [-1]


# ---------------------------------------------------------------------------
# R1 — Caminhos de laço (for e1 in l1 / for e2 in l2)
# ---------------------------------------------------------------------------

def test_r1_elemento_comum_no_fim_da_primeira_lista():
    assert common([1, 2, 3, 4], [4]) == [4]


def test_r1_elemento_comum_no_inicio_da_segunda_lista():
    assert common([8], [8, 1, 2]) == [8]


def test_r1_comparacao_cruzada_entre_todas_as_posicoes():
    assert common([1, 2, 3], [3, 2, 1]) == [1, 2, 3]


# ---------------------------------------------------------------------------
# R1 — Tipos de elementos e comportamento de igualdade do Python
# ---------------------------------------------------------------------------

def test_r1_strings_comuns_sao_ordenadas_lexicograficamente():
    assert common(["b", "a", "c"], ["c", "a"]) == ["a", "c"]


def test_r1_inteiro_e_float_iguais_sao_considerados_comuns():
    # 1 == 1.0 em Python; o set mantém o primeiro encontrado (int)
    assert common([1, 2], [1.0, 3.0]) == [1]


def test_r1_booleanos_seguem_igualdade_de_inteiros():
    assert common([True, False], [1, 0]) == [0, 1]


def test_r1_tuplas_hasheaveis_sao_comparadas():
    assert common([(1, 2), (3, 4)], [(3, 4), (5, 6)]) == [(3, 4)]


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: exceções propagadas)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_como_primeira_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_entrada_none_como_segunda_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        common([1, 2], None)


def test_r1_elementos_nao_hasheaveis_levantam_typeerror():
    # set.add exige elementos hasheáveis; listas internas não são
    with pytest.raises(TypeError):
        common([[1], [2]], [[1], [2]])


def test_r1_elementos_de_tipos_incomparaveis_levantam_typeerror():
    # ordenação de resultado com tipos mistos não comparáveis
    with pytest.raises(TypeError):
        common([1, "a"], [1, "a"])
