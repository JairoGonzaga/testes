import pytest
from alvo import largest_smallest_integers


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_lista_mista():
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_exemplo_docstring_lista_vazia():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_exemplo_docstring_apenas_zero():
    assert largest_smallest_integers([0]) == (None, None)


# R1 — Caminhos: apenas negativos, apenas positivos, ambos

def test_r1_somente_negativos_retorna_maior_negativo_e_none():
    assert largest_smallest_integers([-5, -2, -9]) == (-2, None)


def test_r1_somente_positivos_retorna_none_e_menor_positivo():
    assert largest_smallest_integers([5, 2, 9]) == (None, 2)


def test_r1_negativos_e_positivos_retorna_ambos():
    assert largest_smallest_integers([-5, 3, -2, 7, -9, 1]) == (-2, 1)


# R1 — Valores-limite de 0 (nem negativo nem positivo)

def test_r1_zero_nao_conta_como_negativo_nem_positivo():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_r1_zero_ignorado_com_negativos_e_positivos():
    assert largest_smallest_integers([0, -3, 0, 4, 0]) == (-3, 4)


def test_r1_zero_ignorado_somente_com_negativos():
    assert largest_smallest_integers([0, -1, -7, 0]) == (-1, None)


def test_r1_zero_ignorado_somente_com_positivos():
    assert largest_smallest_integers([0, 1, 7, 0]) == (None, 1)


# R1 — Valores-limite de -1 e 1 (menor magnitude não nula)

def test_r1_menos_um_e_o_maior_negativo_possivel_quando_presente():
    assert largest_smallest_integers([-1, -2, -3]) == (-1, None)


def test_r1_um_e_o_menor_positivo_possivel_quando_presente():
    assert largest_smallest_integers([1, 2, 3]) == (None, 1)


def test_r1_menos_um_e_um_juntos():
    assert largest_smallest_integers([-1, 1]) == (-1, 1)


# R1 — Escolha correta do máximo entre negativos e do mínimo entre positivos

def test_r1_maior_negativo_nao_depende_da_ordem():
    assert largest_smallest_integers([-10, -1, -5]) == (-1, None)
    assert largest_smallest_integers([-1, -5, -10]) == (-1, None)


def test_r1_menor_positivo_nao_depende_da_ordem():
    assert largest_smallest_integers([10, 1, 5]) == (None, 1)
    assert largest_smallest_integers([1, 5, 10]) == (None, 1)


def test_r1_elemento_unico_negativo():
    assert largest_smallest_integers([-4]) == (-4, None)


def test_r1_elemento_unico_positivo():
    assert largest_smallest_integers([4]) == (None, 4)


def test_r1_valores_repetidos():
    assert largest_smallest_integers([-2, -2, 3, 3]) == (-2, 3)


# R1 — Lista vazia e lista somente com zeros

def test_r1_lista_vazia_retorna_none_none():
    assert largest_smallest_integers([]) == (None, None)


def test_r1_lista_somente_zeros_retorna_none_none():
    assert largest_smallest_integers([0, 0]) == (None, None)


# R1 — Valores grandes e pequenos

def test_r1_inteiros_grandes():
    assert largest_smallest_integers([10**12, -10**12, 10**9, -10**9]) == (-10**9, 10**9)


# R1 — Entradas não inteiras (comportamento atual: aceitas pelos filtros de comparação)

def test_r1_floats_sao_considerados_pela_comparacao():
    assert largest_smallest_integers([-1.5, 2.5, -0.5, 0.5]) == (-0.5, 0.5)


def test_r1_float_zero_nao_conta():
    assert largest_smallest_integers([0.0, -0.0]) == (None, None)


# R1 — Entradas inválidas: o código não valida tipos, então comparações mistas levantam TypeError

def test_r1_tipo_invalido_em_lista_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, "2", -3])


def test_r1_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers([1, None, -3])


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(5)


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        largest_smallest_integers(None)


# R1 — Tipo de retorno

def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = largest_smallest_integers([1, -1])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_retorno_tupla_com_none_quando_vazia():
    resultado = largest_smallest_integers([])
    assert isinstance(resultado, tuple)
    assert resultado == (None, None)
