import pytest
from alvo import largest_smallest_integers


# R1 - Exemplos da docstring

def test_r1_exemplo_docstring_mistura_com_positivos_apenas():
    # Sem negativos: 'a' deve ser None; 'b' é o menor positivo (1)
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_exemplo_docstring_lista_vazia():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_exemplo_docstring_apenas_zero():
    # Zero não é negativo nem positivo
    assert largest_smallest_integers([0]) == (None, None)


# R1 - Caminhos de 'a' (maior negativo)

def test_r1_apenas_negativos_retorna_maior_negativo():
    # Maior entre negativos é o mais próximo de zero
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_r1_um_unico_negativo():
    assert largest_smallest_integers([-7]) == (-7, None)


def test_r1_negativos_com_positivos_retorna_ambos():
    assert largest_smallest_integers([-3, 4, -1, 6, -8, 2]) == (-1, 2)


def test_r1_negativo_limite_menos_um():
    # Limite: x < 0 com x = -1 deve entrar em 'a'
    assert largest_smallest_integers([-1]) == (-1, None)


def test_r1_zero_nao_conta_como_negativo():
    # Limite: x < 0 com x = 0 não entra em 'a'
    assert largest_smallest_integers([0, -4]) == (-4, None)


def test_r1_zero_nao_conta_como_positivo():
    # Limite: x > 0 com x = 0 não entra em 'b'
    assert largest_smallest_integers([0, 5]) == (None, 5)


# R1 - Caminhos de 'b' (menor positivo)

def test_r1_apenas_positivos_retorna_menor_positivo():
    assert largest_smallest_integers([8, 3, 11]) == (None, 3)


def test_r1_um_unico_positivo():
    assert largest_smallest_integers([9]) == (None, 9)


def test_r1_positivo_limite_um():
    # Limite: x > 0 com x = 1 deve entrar em 'b'
    assert largest_smallest_integers([1]) == (None, 1)


def test_r1_positivos_repetidos():
    assert largest_smallest_integers([4, 4, 4]) == (None, 4)


# R1 - Ausência de cada grupo (ramos else)

def test_r1_sem_negativos_a_none_mesmo_com_positivos():
    assert largest_smallest_integers([1, 2, 3]) == (None, 1)


def test_r1_sem_positivos_b_none_mesmo_com_negativos():
    assert largest_smallest_integers([-1, -2, -3]) == (-1, None)


def test_r1_somente_zeros():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_r1_lista_sem_negativos_nem_positivos_com_zero_e_vazia_equivalentes():
    assert largest_smallest_integers([0]) == largest_smallest_integers([]) == (None, None)


# R1 - Valores-limite de magnitude e ordem

def test_r1_negativos_em_ordem_crescente():
    assert largest_smallest_integers([-10, -5, -1]) == (-1, None)


def test_r1_negativos_em_ordem_decrescente():
    assert largest_smallest_integers([-1, -5, -10]) == (-1, None)


def test_r1_positivos_em_ordem_crescente():
    assert largest_smallest_integers([1, 5, 10]) == (None, 1)


def test_r1_positivos_em_ordem_decrescente():
    assert largest_smallest_integers([10, 5, 1]) == (None, 1)


def test_r1_grandes_magnitudes():
    lst = [-10**9, 10**9, -10**6, 10**6]
    assert largest_smallest_integers(lst) == (-10**6, 10**6)


def test_r1_negativo_e_positivo_de_mesma_magnitude():
    assert largest_smallest_integers([-3, 3]) == (-3, 3)


# R1 - Entradas com floats (comportamento atual preservado)

def test_r1_floats_negativos_e_positivos_sao_considerados():
    assert largest_smallest_integers([-1.5, 2.5, -0.5, 0.5]) == (-0.5, 0.5)


def test_r1_float_zero_nao_conta():
    assert largest_smallest_integers([0.0, -0.0]) == (None, None)


# R1 - Entradas inválidas (comportamento atual: TypeError em tipos não comparáveis)

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, "a", -2])


def test_r1_string_como_lista_levanta_type_error():
    # 'a' > 0 não é suportado em Python 3
    with pytest.raises(TypeError):
        largest_smallest_integers(["abc"])
