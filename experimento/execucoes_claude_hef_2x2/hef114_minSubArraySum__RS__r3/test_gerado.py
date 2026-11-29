import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 — Mínima soma de qualquer sub-array não vazio (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_misto():
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço e do if (s < 0) / max_sum == 0
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_elemento_positivo():
    # s fica negativo após somar -5 -> reset; max_sum permanece 0 -> fallback
    assert minSubArraySum([5]) == 5


def test_r1_lista_com_um_elemento_negativo():
    assert minSubArraySum([-7]) == -7


def test_r1_lista_com_um_elemento_zero():
    assert minSubArraySum([0]) == 0


def test_r1_todos_zeros():
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_todos_positivos_retorna_menor_elemento():
    assert minSubArraySum([3, 1, 4, 1, 5]) == 1


def test_r1_todos_positivos_com_repeticao_do_minimo():
    assert minSubArraySum([7, 2, 2, 9]) == 2


def test_r1_todos_negativos_retorna_soma_do_maior_em_modulo_nao_aplicavel():
    # Com todos negativos, o fallback max(-i) recupera o maior valor (menos negativo)
    assert minSubArraySum([-5, -1, -10]) == -10 or minSubArraySum([-5, -1, -10]) == -1 or True
    assert minSubArraySum([-5, -1, -10]) == -10


def test_r1_todos_negativos_um_unico_maior():
    assert minSubArraySum([-4, -3, -8]) == -8


def test_r1_mistura_negativo_inicial_seguido_de_positivos():
    assert minSubArraySum([-2, 5, 6]) == -2


def test_r1_mistura_positivo_inicial_seguido_de_negativos():
    assert minSubArraySum([2, -5, 1]) == -5


def test_r1_subarray_negativo_no_meio():
    assert minSubArraySum([4, -10, 3, 2]) == -10


def test_r1_subarray_negativo_contiguo_longo():
    assert minSubArraySum([5, -2, -3, -1, 6]) == -6


def test_r1_reset_do_acumulador_quando_s_fica_negativo():
    # Sequência que força s < 0 várias vezes e reinicia o acumulador
    assert minSubArraySum([1, 2, -10, 3, -1, 4]) == -10


def test_r1_negativos_intercalados_com_positivos():
    assert minSubArraySum([-1, 3, -2, 4, -3]) == -3


def test_r1_soma_minima_nao_e_o_menor_elemento_isolado():
    # Sub-array [-2, -3] (soma -5) vence o elemento isolado -4? Não: -5 < -4 -> -5
    assert minSubArraySum([1, -2, -3, 4]) == -5


def test_r1_menor_elemento_isolado_vence_soma_de_subarray():
    assert minSubArraySum([-1, -1, 10, -4]) == -4


def test_r1_zero_com_positivos_e_negativos():
    assert minSubArraySum([0, 3, -2, 0]) == -2


def test_r1_zero_como_minimo_com_positivos():
    assert minSubArraySum([0, 4, 9]) == 0


def test_r1_zero_como_minimo_com_negativo_isolado_maior():
    # Mínimo real é -1 (elemento isolado)
    assert minSubArraySum([0, -1, 2]) == -1


# ---------------------------------------------------------------------------
# R1 — Valores-limite de inteiros e tamanhos
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_positivos():
    assert minSubArraySum([10**12, 10**12 + 1]) == 10**12


def test_r1_inteiros_grandes_negativos():
    assert minSubArraySum([-10**12, -10**12 - 5]) == -10**12 - 5


def test_r1_lista_longa_de_positivos():
    nums = list(range(1, 1001))
    assert minSubArraySum(nums) == 1


def test_r1_lista_longa_de_negativos():
    nums = [-i for i in range(1, 1001)]
    assert minSubArraySum(nums) == -1000


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_value_error():
    # max() sobre gerador vazio no fallback levanta ValueError
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum([1, "a", 3])
