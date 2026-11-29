import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_positivos():
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum == 0 ao final do laço (fallback com max(-num))
# Ocorre quando nenhum subarray de soma negativa é encontrado pelo laço,
# ex.: todos os elementos positivos.
# ---------------------------------------------------------------------------

def test_r1_fallback_todos_positivos_retorna_menor_elemento():
    # max_sum permanece 0 -> fallback: max(-x) = -1 -> min_sum = 1
    assert minSubArraySum([5, 1, 3]) == 1


def test_r1_fallback_elemento_unico_positivo():
    assert minSubArraySum([7]) == 7


def test_r1_fallback_elemento_unico_negativo():
    assert minSubArraySum([-7]) == -7


def test_r1_fallback_elemento_unico_zero():
    # max_sum == 0 -> fallback: max(-0) = 0 -> min_sum = 0
    assert minSubArraySum([0]) == 0


def test_r1_fallback_todos_zeros():
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_fallback_zeros_e_positivos():
    assert minSubArraySum([0, 4, 2]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum > 0 (laço produz soma positiva de -num)
# ---------------------------------------------------------------------------

def test_r1_max_sum_positivo_subarray_negativo_no_meio():
    assert minSubArraySum([3, -5, 2]) == -5


def test_r1_max_sum_positivo_subarray_negativo_no_inicio():
    assert minSubArraySum([-4, 1, 1]) == -4


def test_r1_max_sum_positivo_subarray_negativo_no_fim():
    assert minSubArraySum([1, 1, -4]) == -4


def test_r1_subarray_de_varios_elementos_negativos():
    assert minSubArraySum([1, -2, -3, 4]) == -5


def test_r1_subarray_negativo_contiguo_e_nao_global():
    # soma mínima é -3 (subarray [-3]) e não -1 nem -2
    assert minSubArraySum([2, -1, -3, 2]) == -4


# ---------------------------------------------------------------------------
# R1 — Caminho: condição `if (s < 0)` — limite (s == 0, s < 0, s > 0)
# ---------------------------------------------------------------------------

def test_r1_limite_s_igual_zero_nao_reinicia_mas_sem_efeito():
    # Elementos que levam s exatamente a 0 (num == 0 em [0] ou soma cancelada)
    assert minSubArraySum([0, -3]) == -3


def test_r1_limite_s_zero_apos_cancelamento():
    # [1, -1] -> s vai a 0 após o segundo elemento, depois [2] ...
    assert minSubArraySum([1, -1, 2]) == -1


def test_r1_limite_s_negativo_reinicia_para_zero():
    # Primeiro elemento grande positivo faz s negativo, reinicia em 0
    assert minSubArraySum([10, 1, 1]) == 1


def test_r1_limite_s_positivo_acumula():
    # s acumula -num positivo; max_sum guarda o melhor
    assert minSubArraySum([-1, -1, -1]) == -3


# ---------------------------------------------------------------------------
# R1 — Caminho: max(s, max_sum) — quando s supera max_sum e quando não supera
# ---------------------------------------------------------------------------

def test_r1_max_atualiza_quando_s_maior():
    assert minSubArraySum([-2, -2, -2, 1]) == -6


def test_r1_max_mantem_quando_max_sum_maior():
    # max_sum guarda -(-5)=5 e depois s menor não substitui
    assert minSubArraySum([-5, 1, 1]) == -5


# ---------------------------------------------------------------------------
# R1 — Entradas de valores grandes e mistos
# ---------------------------------------------------------------------------

def test_r1_valores_grandes_negativos():
    assert minSubArraySum([-1000000, -2000000]) == -3000000


def test_r1_valores_grandes_positivos():
    assert minSubArraySum([1000000, 2000000]) == 1000000


def test_r1_mistura_com_subarray_otimo_no_meio():
    assert minSubArraySum([4, -1, -2, -3, 5]) == -6


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_levanta_value_error():
    # max() sobre iterável vazio no fallback
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        minSubArraySum([1, "a", 3])
