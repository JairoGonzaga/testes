import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_positivos_com_minimo_1():
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum == 0 ao final (fallback com max(-i for i in nums))
# ---------------------------------------------------------------------------

def test_r1_fallback_lista_unitaria_positiva():
    # s = -5 -> s<0 -> s=0; max_sum permanece 0 -> fallback: max(-5) = -5 -> min_sum = 5
    assert minSubArraySum([5]) == 5


def test_r1_fallback_lista_unitaria_negativa():
    assert minSubArraySum([-5]) == -5


def test_r1_fallback_lista_unitaria_zero():
    assert minSubArraySum([0]) == 0


def test_r1_fallback_todos_positivos():
    assert minSubArraySum([1, 2, 3]) == 1


def test_r1_fallback_todos_zeros():
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_fallback_positivos_com_zero_inicial():
    assert minSubArraySum([0, 2, 3]) == 0


def test_r1_fallback_positivos_com_zero_final():
    assert minSubArraySum([2, 3, 0]) == 0


def test_r1_fallback_todos_positivos_grandes():
    assert minSubArraySum([100, 200, 300]) == 100


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum > 0 (subarray de soma mínima obtido pelo acumulador)
# ---------------------------------------------------------------------------

def test_r1_max_sum_positivo_com_um_negativo_isolado():
    # nums=[-3, 1]: s=3 -> max=3; s=3-1=2 -> max=3 -> min_sum=-3
    assert minSubArraySum([-3, 1]) == -3


def test_r1_max_sum_positivo_subarray_no_meio():
    assert minSubArraySum([1, -5, 2]) == -5


def test_r1_max_sum_positivo_subarray_no_inicio():
    assert minSubArraySum([-10, 1, 2]) == -10


def test_r1_max_sum_positivo_subarray_no_fim():
    assert minSubArraySum([1, 2, -10]) == -10


def test_r1_max_sum_positivo_subarray_bloco():
    assert minSubArraySum([3, -4, -2, 5]) == 6


def test_r1_max_sum_positivo_elemento_extremo_negativo():
    assert minSubArraySum([-1000, 1, 1, 1]) == -1000


# ---------------------------------------------------------------------------
# R1 — Ramo `if (s < 0)` nos dois lados e reinício do acumulador
# ---------------------------------------------------------------------------

def test_r1_acumulador_reinicia_quando_negativo():
    # s: -2 -> 2 -> ... valor de s fica negativo e é zerado
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_acumulador_nao_reinicia_s_igual_zero_limite():
    # s exatamente 0 (não < 0): max_sum permanece 0
    assert minSubArraySum([1, -1, 2]) == -1


def test_r1_acumulador_limite_s_igual_zero_seguido_de_positivo():
    assert minSubArraySum([0, 0, 4]) == 0


def test_r1_acumulador_reinicio_apos_negativo_preserva_max():
    assert minSubArraySum([-1, 5, -1, 5]) == -5


def test_r1_acumulador_s_negativo_no_limite_minimo():
    # s = -1 (num=1) -> reinicia para 0
    assert minSubArraySum([1, 1]) == 1


# ---------------------------------------------------------------------------
# R1 — Valores-limite de max() e de -num
# ---------------------------------------------------------------------------

def test_r1_limite_max_sum_maior_que_zero_estritamente():
    assert minSubArraySum([-1, 1]) == -1


def test_r1_limite_max_sum_comparacao_com_zero_exato():
    assert minSubArraySum([0, -1]) == 0


def test_r1_inteiros_grandes():
    assert minSubArraySum([10**12, -10**12]) == -10**12


def test_r1_negativos_consecutivos_subarray_completo():
    assert minSubArraySum([-1, -2, -3]) == -6


def test_r1_mistura_com_subarray_otimo_no_final():
    assert minSubArraySum([5, 4, -20, 1]) == -20


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / borda
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_valueerror():
    # max() sobre gerador vazio levanta ValueError
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        minSubArraySum(None)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        minSubArraySum([1, "a", 3])


def test_r1_floats_retornam_float():
    assert minSubArraySum([1.5, -2.5, 3.0]) == -2.5
