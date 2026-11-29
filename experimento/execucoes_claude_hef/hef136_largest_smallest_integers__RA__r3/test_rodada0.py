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
# R1 - Caminhos do filtro de negativos (smallest) e positivos (largest)
# ---------------------------------------------------------------------------

def test_r1_somente_negativos_retorna_maior_negativo_e_none():
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_r1_somente_positivos_retorna_none_e_menor_positivo():
    assert largest_smallest_integers([5, 2, 9]) == (None, 2)


def test_r1_negativos_e_positivos_retorna_ambos():
    assert largest_smallest_integers([-3, 7, -1, 4]) == (-1, 4)


def test_r1_zero_nao_conta_como_negativo_nem_positivo():
    assert largest_smallest_integers([0, -4, 0, 6, 0]) == (-4, 6)


def test_r1_apenas_zeros_retorna_none_none():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_r1_um_unico_negativo():
    assert largest_smallest_integers([-1]) == (-1, None)


def test_r1_um_unico_positivo():
    assert largest_smallest_integers([1]) == (None, 1)


# ---------------------------------------------------------------------------
# R1 - Valores-limite ao redor de zero (comparações x < 0 e x > 0)
# ---------------------------------------------------------------------------

def test_r1_limite_menos_um_e_um():
    # -1 é o negativo mais próximo de zero; 1 é o positivo mais próximo
    assert largest_smallest_integers([-1, 1]) == (-1, 1)


def test_r1_limite_zero_fora_do_filtro_negativo():
    # 0 não satisfaz x < 0, portanto não deve ser o "maior negativo"
    assert largest_smallest_integers([0, -1]) == (-1, None)


def test_r1_limite_zero_fora_do_filtro_positivo():
    # 0 não satisfaz x > 0, portanto não deve ser o "menor positivo"
    assert largest_smallest_integers([0, 1]) == (None, 1)


def test_r1_limite_zero_sozinho_com_negativo_e_positivo():
    assert largest_smallest_integers([-10, 0, 10]) == (-10, 10)


# ---------------------------------------------------------------------------
# R1 - Seleção correta de max/min (extremos corretos, não o primeiro/último)
# ---------------------------------------------------------------------------

def test_r1_maior_negativo_nao_e_o_primeiro_nem_o_ultimo():
    assert largest_smallest_integers([-10, -1, -5]) == (-1, None)


def test_r1_menor_positivo_nao_e_o_primeiro_nem_o_ultimo():
    assert largest_smallest_integers([10, 1, 5]) == (None, 1)


def test_r1_negativo_mais_proximo_de_zero_com_extremos_intermediarios():
    assert largest_smallest_integers([-100, -50, -2, -77]) == (-2, None)


def test_r1_positivo_mais_proximo_de_zero_com_extremos_intermediarios():
    assert largest_smallest_integers([100, 50, 2, 77]) == (None, 2)


def test_r1_repetidos_mesmo_valor_extremo():
    assert largest_smallest_integers([-3, -3, 3, 3]) == (-3, 3)


# ---------------------------------------------------------------------------
# R1 - Entradas com ordem variada e tipos numéricos inteiros grandes
# ---------------------------------------------------------------------------

def test_r1_ordem_crescente_com_negativos_e_positivos():
    assert largest_smallest_integers([-9, -4, -1, 1, 4, 9]) == (-1, 1)


def test_r1_ordem_decrescente_com_negativos_e_positivos():
    assert largest_smallest_integers([9, 4, 1, -1, -4, -9]) == (-1, 1)


def test_r1_inteiros_grandes():
    assert largest_smallest_integers([-10**12, 10**12, -10**6, 10**6]) == (-10**6, 10**6)


def test_r1_lista_com_um_zero_e_um_negativo_e_positivo_iguais_em_modulo():
    assert largest_smallest_integers([-7, 7, 0]) == (-7, 7)


# ---------------------------------------------------------------------------
# R1 - Entradas com floats (comportamento atual: aceita e compara normalmente)
# ---------------------------------------------------------------------------

def test_r1_floats_negativos_e_positivos():
    assert largest_smallest_integers([-0.5, 0.25, -2.0, 3.5]) == (-0.5, 0.25)


def test_r1_float_zero_nao_conta_como_extremo():
    assert largest_smallest_integers([0.0, -0.1, 0.1]) == (-0.1, 0.1)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / não tratadas explicitamente pelo código atual
# ---------------------------------------------------------------------------

def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(None)


def test_r1_lista_com_string_levanta_type_error():
    # 'a' < 0 gera TypeError ao ser comparado com int
    with pytest.raises(TypeError):
        largest_smallest_integers([1, "a", -2])


def test_r1_lista_com_none_interna_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, None, -2])


def test_r1_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(42)
