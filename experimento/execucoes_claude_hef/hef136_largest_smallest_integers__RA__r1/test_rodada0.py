import pytest

from alvo import largest_smallest_integers


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_lista_mista():
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_exemplo_docstring_lista_vazia():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_exemplo_docstring_apenas_zero():
    assert largest_smallest_integers([0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Caminho: smallest vazio (sem negativos) / largest vazio (sem positivos)
# ---------------------------------------------------------------------------

def test_r1_sem_negativos_retorna_none_para_a():
    assert largest_smallest_integers([1, 2, 3]) == (None, 1)


def test_r1_sem_positivos_retorna_none_para_b():
    assert largest_smallest_integers([-1, -2, -3]) == (-1, None)


def test_r1_com_negativos_e_positivos_retorna_ambos():
    assert largest_smallest_integers([-5, -2, 3, 7]) == (-2, 3)


def test_r1_apenas_zeros_retorna_none_none():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de x < 0 e x > 0
# ---------------------------------------------------------------------------

def test_r1_limite_menos_um_e_considerado_negativo():
    assert largest_smallest_integers([-1]) == (-1, None)


def test_r1_limite_um_e_considerado_positivo():
    assert largest_smallest_integers([1]) == (None, 1)


def test_r1_zero_nao_entra_em_negativos_nem_positivos():
    assert largest_smallest_integers([0, -1, 1]) == (-1, 1)


def test_r1_zero_com_positivos_nao_altera_menor_positivo():
    assert largest_smallest_integers([0, 5]) == (None, 5)


def test_r1_zero_com_negativos_nao_altera_maior_negativo():
    assert largest_smallest_integers([0, -5]) == (-5, None)


# ---------------------------------------------------------------------------
# R1 - max() sobre negativos e min() sobre positivos
# ---------------------------------------------------------------------------

def test_r1_maior_negativo_e_o_mais_proximo_de_zero():
    assert largest_smallest_integers([-10, -1, -5]) == (-1, None)


def test_r1_menor_positivo_e_o_mais_proximo_de_zero():
    assert largest_smallest_integers([10, 1, 5]) == (None, 1)


def test_r1_um_unico_negativo_e_um_unico_positivo():
    assert largest_smallest_integers([-7, 9]) == (-7, 9)


# ---------------------------------------------------------------------------
# R1 - Ordem da lista não afeta o resultado
# ---------------------------------------------------------------------------

def test_r1_ordem_da_lista_nao_altera_resultado():
    assert largest_smallest_integers([7, -3, 1, -8, 4]) == (-3, 1)
    assert largest_smallest_integers([-8, 4, 1, 7, -3]) == (-3, 1)


# ---------------------------------------------------------------------------
# R1 - Duplicatas
# ---------------------------------------------------------------------------

def test_r1_duplicatas_positivas_e_negativas():
    assert largest_smallest_integers([-2, -2, 3, 3]) == (-2, 3)


# ---------------------------------------------------------------------------
# R1 - Valores grandes e pequenos
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes():
    assert largest_smallest_integers([10**12, -10**12, 10**9, -10**9]) == (-10**9, 10**9)


# ---------------------------------------------------------------------------
# R1 - Entradas com floats (comportamento atual: filtram e comparam normalmente)
# ---------------------------------------------------------------------------

def test_r1_floats_negativos_e_positivos_sao_comparados():
    assert largest_smallest_integers([-0.5, -1.5, 0.5, 2.5]) == (-0.5, 0.5)


def test_r1_float_zero_nao_entra_em_nenhum_lado():
    assert largest_smallest_integers([0.0, -0.0]) == (None, None)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: tipos não numéricos levantam TypeError
# ---------------------------------------------------------------------------

def test_r1_entrada_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, "2", 3])


def test_r1_entrada_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, None, -1])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(None)
