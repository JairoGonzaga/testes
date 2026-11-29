import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 — Mínimo da soma de qualquer sub-array não vazio (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_2():
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminho: laço percorre elementos; s recebe -num; reset quando s < 0
# ---------------------------------------------------------------------------

def test_r1_elemento_unico_positivo():
    # s = -5 -> s < 0 -> reset; max_sum permanece 0 -> fallback max(-5) = -5 -> -(-5)=5
    assert minSubArraySum([5]) == 5


def test_r1_elemento_unico_negativo():
    # s = 3 > 0; max_sum = 3; retorno -3
    assert minSubArraySum([-3]) == -3


def test_r1_elemento_zero():
    # s = -0 = 0; não é < 0; max_sum = max(0, 0) = 0 -> fallback max(-0) = 0 -> -0 == 0
    assert minSubArraySum([0]) == 0


def test_r1_todos_positivos():
    assert minSubArraySum([1, 2, 3]) == -6


def test_r1_todos_negativos():
    assert minSubArraySum([-10, -20, -30]) == -60


def test_r1_misto_com_subarray_negativo_no_meio():
    # Melhor sub-array de soma mínima: [-5, -1] -> -6
    assert minSubArraySum([3, -5, -1, 4]) == -6


def test_r1_subarray_minimo_no_inicio():
    assert minSubArraySum([-7, 2, 3]) == -7


def test_r1_subarray_minimo_no_fim():
    assert minSubArraySum([2, 3, -9]) == -9


def test_r1_subarray_minimo_com_soma_de_varios():
    assert minSubArraySum([1, -1, -2, 5, -3]) == -3


def test_r1_reset_quando_s_fica_negativo_no_meio():
    # Após reset, o algoritmo continua a varredura corretamente
    assert minSubArraySum([5, 6, -20, 1, 2]) == -20


def test_r1_soma_nula_com_elementos_positivos_e_negativos():
    # max_sum acumulado > 0 em alguma janela; comportamento atual
    assert minSubArraySum([1, -1]) == 1


def test_r1_zero_entre_positivos():
    assert minSubArraySum([2, 0, 4]) == 0


def test_r1_zero_entre_negativos():
    assert minSubArraySum([-2, 0, -4]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum == 0 -> fallback max(-i for i in nums)
# ---------------------------------------------------------------------------

def test_r1_fallback_todos_zeros():
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_fallback_zero_e_negativos_sem_soma_positiva():
    # max_sum fica 0 -> fallback: max(-i) = 2 -> retorna -2
    assert minSubArraySum([-1, -2, 0]) == -2


def test_r1_fallback_com_positivos_quando_max_sum_zero():
    # Sequência que mantém max_sum == 0 e exige fallback
    assert minSubArraySum([-4, -4]) == -8


# ---------------------------------------------------------------------------
# R1 — Valores-limite de comparações (s < 0, s == 0, max_sum == 0, s > max_sum)
# ---------------------------------------------------------------------------

def test_r1_limite_s_igual_a_zero_nao_reseta_mas_nao_aumenta_max():
    # s chega exatamente a 0 (não < 0)
    assert minSubArraySum([-2, 2, -3]) == -3


def test_r1_limite_s_um_acima_de_zero():
    assert minSubArraySum([-1, 2]) == -1


def test_r1_limite_s_um_abaixo_de_zero_reseta():
    assert minSubArraySum([1, 2]) == -3


def test_r1_limite_max_sum_igual_a_s():
    assert minSubArraySum([3, -3]) == 3


def test_r1_inteiros_grandes():
    assert minSubArraySum([10**9, -10**9]) == 10**9


def test_r1_inteiros_grandes_negativos():
    assert minSubArraySum([-10**9, -10**9]) == 2 * 10**9 * -1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: levanta exceção)
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_levanta_value_error():
    # max() sobre sequência vazia no fallback
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum(42)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum([1, "a", 3])
