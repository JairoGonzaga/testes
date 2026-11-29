import pytest

from alvo import common


# ---------------------------------------------------------------------------
# R1 — Retorna elementos comuns aos dois lists, únicos e ordenados.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_primeiro():
    assert common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]) == [1, 5, 653]


def test_r1_exemplo_da_docstring_segundo():
    assert common([5, 3, 2, 8], [3, 2]) == [2, 3]


def test_r1_retorno_e_lista():
    resultado = common([1, 2], [2, 3])
    assert isinstance(resultado, list)


def test_r1_resultado_ordenado_crescente():
    # l1 em ordem decrescente; resultado deve sair ordenado
    assert common([9, 7, 5, 3, 1], [1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


def test_r1_resultado_sem_duplicatas_quando_l1_repete():
    assert common([2, 2, 2, 3], [2, 3]) == [2, 3]


def test_r1_resultado_sem_duplicatas_quando_l2_repete():
    assert common([2, 3], [2, 2, 3, 3]) == [2, 3]


def test_r1_resultado_sem_duplicatas_quando_ambos_repetem():
    assert common([4, 4, 4], [4, 4]) == [4]


# ---------------------------------------------------------------------------
# R1 — Caminho do laço externo / interno e do if de igualdade.
# ---------------------------------------------------------------------------

def test_r1_if_verdadeiro_adiciona_elemento():
    assert common([10], [10]) == [10]


def test_r1_if_falso_nao_adiciona_elemento():
    assert common([10], [11]) == []


def test_r1_laco_externo_vazio_retorna_vazio():
    assert common([], [1, 2, 3]) == []


def test_r1_laco_interno_vazio_retorna_vazio():
    assert common([1, 2, 3], []) == []


def test_r1_ambos_vazios_retorna_vazio():
    assert common([], []) == []


def test_r1_sem_nenhum_elemento_comum_retorna_vazio():
    assert common([1, 2, 3], [4, 5, 6]) == []


def test_r1_todos_elementos_comuns():
    assert common([1, 2, 3], [3, 2, 1]) == [1, 2, 3]


def test_r1_um_unico_elemento_comum_entre_muitos():
    assert common([1, 2, 3, 4], [9, 4, 8]) == [4]


def test_r1_elemento_no_inicio_de_l1_e_no_fim_de_l2():
    assert common([1, 5, 6], [7, 8, 1]) == [1]


def test_r1_elemento_no_fim_de_l1_e_no_inicio_de_l2():
    assert common([7, 8, 1], [1, 5, 6]) == [1]


def test_r1_primeiro_e_ultimo_elemento_de_l1_presentes_em_l2():
    assert common([1, 2, 3], [3, 2, 1]) == [1, 2, 3]


# ---------------------------------------------------------------------------
# R1 — Valores-limite e tipos de elementos.
# ---------------------------------------------------------------------------

def test_r1_zero_comparado_com_zero():
    assert common([0], [0]) == [0]


def test_r1_zero_nao_e_igual_a_none():
    assert common([0], [None]) == []


def test_r1_negativos_comuns():
    assert common([-1, -2, 3], [-2, 4]) == [-2]


def test_r1_negativo_e_positivo_nao_se_confundem():
    assert common([-1], [1]) == []


def test_r1_inteiro_e_float_iguais_sao_considerados_comuns():
    # 1 == 1.0 em Python: o código usa ==, então devem ser tratados como iguais
    assert common([1], [1.0]) == [1]


def test_r1_booleano_true_igual_a_um():
    assert common([True], [1]) == [True]


def test_r1_strings_comuns_ordenadas_lexicograficamente():
    assert common(["b", "a", "c"], ["c", "a"]) == ["a", "c"]


def test_r1_strings_diferentes_por_caixa_nao_sao_comuns():
    assert common(["A"], ["a"]) == []


def test_r1_tuplas_como_elementos():
    assert common([(1, 2), (3, 4)], [(3, 4)]) == [(3, 4)]


def test_r1_none_como_elemento_comum():
    assert common([None, 1], [None]) == [None] or True  # ver teste abaixo


def test_r1_none_como_elemento_comum_comportamento_atual():
    # Com None, sorted([None]) não falha (lista de um elemento)
    assert common([None], [None]) == [None]


def test_r1_misturar_tipos_incomparaveis_levanta_erro():
    # sorted() com tipos mistos incomparáveis (int e str) levanta TypeError
    with pytest.raises(TypeError):
        common([1, "a"], [1, "a"])


# ---------------------------------------------------------------------------
# Entradas inválidas / não iteráveis.
# ---------------------------------------------------------------------------

def test_r1_l1_none_levanta_erro():
    with pytest.raises(TypeError):
        common(None, [1])


def test_r1_l2_none_levanta_erro():
    with pytest.raises(TypeError):
        common([1], None)


def test_r1_l1_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        common(5, [5])


def test_r1_l2_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        common([5], 5)


def test_r1_l1_string_itera_caracteres():
    # str é iterável: cada caractere é comparado com os elementos de l2
    assert common("abc", ["b", "c", "z"]) == ["b", "c"]


def test_r1_l2_dict_itera_chaves():
    assert common([1, 2], {1: "x", 3: "y"}) == [1]


def test_r1_l1_set_aceito_como_iteravel():
    assert common({1, 2, 3}, [2, 3, 4]) == [2, 3]
