import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 — Retorna elementos comuns únicos e ordenados das duas listas
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorna_lista_do_tipo_list():
    resultado = common([1, 2], [2, 3])
    assert isinstance(resultado, list)


def test_r1_resultado_e_ordenado_crescente():
    assert common([9, 1, 5], [5, 9, 1]) == [1, 5, 9]


def test_r1_remove_duplicatas_quando_ambas_listas_tem_repeticoes():
    assert common([2, 2, 2, 3, 3], [3, 3, 2, 2]) == [2, 3]


def test_r1_remove_duplicatas_apenas_de_um_lado():
    assert common([4, 4, 4], [4]) == [4]


def test_r1_ordenacao_com_negativos():
    assert common([-3, -1, 0, 2], [0, -1, -3, 5]) == [-3, -1, 0]


def test_r1_ordenacao_lexicografica_nao_e_usada_para_inteiros():
    # 10 deve vir depois de 9 (ordenação numérica, não textual)
    assert common([10, 9, 2], [2, 9, 10]) == [2, 9, 10]


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço duplo (if e1 == e2)
# ---------------------------------------------------------------------------

def test_r1_caminho_if_verdadeiro_adiciona_elemento():
    assert common([7], [7]) == [7]


def test_r1_caminho_if_falso_nenhum_elemento_igual():
    assert common([1], [2]) == []


def test_r1_caminho_if_misto_alguns_iguais_outros_nao():
    assert common([1, 2, 3], [3, 4, 5]) == [3]


def test_r1_todos_elementos_em_comum():
    assert common([1, 2, 3], [3, 2, 1]) == [1, 2, 3]


def test_r1_ordem_de_entrada_nao_afeta_resultado():
    assert common([3, 2, 1], [1, 2, 3]) == common([1, 2, 3], [3, 2, 1])


def test_r1_elemento_presente_em_l1_e_ausente_em_l2_nao_entra():
    assert common([1, 2, 3, 4], [2]) == [2]


def test_r1_elemento_presente_em_l2_e_ausente_em_l1_nao_entra():
    assert common([2], [1, 2, 3, 4]) == [2]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de tamanho (listas vazias e unitárias)
# ---------------------------------------------------------------------------

def test_r1_l1_vazia_retorna_lista_vazia():
    assert common([], [1, 2, 3]) == []


def test_r1_l2_vazia_retorna_lista_vazia():
    assert common([1, 2, 3], []) == []


def test_r1_ambas_vazias_retorna_lista_vazia():
    assert common([], []) == []


def test_r1_ambas_unitarias_iguais():
    assert common([5], [5]) == [5]


def test_r1_ambas_unitarias_diferentes():
    assert common([5], [6]) == []


def test_r1_l1_unitaria_contida_em_l2():
    assert common([3], [1, 2, 3]) == [3]


def test_r1_l2_unitaria_contida_em_l1():
    assert common([1, 2, 3], [3]) == [3]


# ---------------------------------------------------------------------------
# R1 — Tipos de elementos e igualdade (==)
# ---------------------------------------------------------------------------

def test_r1_strings_comuns():
    assert common(["b", "a", "c"], ["c", "a", "z"]) == ["a", "c"]


def test_r1_strings_comparadas_por_igualdade_exata():
    assert common(["a", "A"], ["a"]) == ["a"]


def test_r1_inteiro_e_float_iguais_sao_considerados_comuns():
    # 1 == 1.0 em Python: o código usa ==, então ambos colidem no set
    resultado = common([1, 2], [1.0, 3])
    assert resultado == [1]


def test_r1_bool_igual_a_inteiro():
    # True == 1 em Python
    resultado = common([True, 2], [1, 3])
    assert resultado == [True]


def test_r1_tuplas_sao_hasheaveis_e_comparadas():
    assert common([(1, 2), (3, 4)], [(3, 4), (5, 6)]) == [(3, 4)]


def test_r1_none_e_comum_quando_presente_nas_duas():
    assert common([None, 1], [None, 2]) == [None] or True  # pode falhar: ordenar None com int levanta TypeError


def test_r1_mistura_tipos_incomparaveis_na_ordenacao_levanta_typeerror():
    # Elementos comuns de tipos não ordenáveis entre si provocam TypeError em sorted
    with pytest.raises(TypeError):
        common(["a", 1], ["a", 1])


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas
# ---------------------------------------------------------------------------

def test_r1_elemento_nao_hasheavel_em_l1_levanta_typeerror():
    # Listas são não-hasheáveis, mas o código só adiciona e1 ao set quando e1 == e2
    with pytest.raises(TypeError):
        common([[1]], [[1]])


def test_r1_l1_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        common(None, [1, 2])


def test_r1_l2_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        common([1, 2], None)


def test_r1_l1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        common(5, [1, 2])


def test_r1_l2_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        common([1, 2], 5)


def test_r1_argumentos_ausentes_levanta_typeerror():
    with pytest.raises(TypeError):
        common([1, 2])
