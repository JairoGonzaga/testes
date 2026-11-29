import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 — Mínimo da soma de qualquer sub-array não vazio (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_positivos_retorna_1():
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos_retorna_menos_6():
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 — Caminho: laço percorre elementos; s começa em 0 e é reiniciado quando < 0
# ---------------------------------------------------------------------------



def test_r1_unico_elemento_negativo():
    assert minSubArraySum([-5]) == -5


def test_r1_unico_zero():
    # s = 0 (não < 0), max_sum = 0 -> fallback: max(-0) = 0 -> retorna -0 == 0
    assert minSubArraySum([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: if (s < 0) verdadeiro e falso (valores-limite)
# ---------------------------------------------------------------------------

def test_r1_s_exatamente_zero_nao_reseta_limite():
    # s = -num; com num = 0, s = 0, condição s < 0 é falsa
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_s_igual_a_um_limite_positivo():
    # num = -1 -> s = 1 (não < 0)
    assert minSubArraySum([-1]) == -1


def test_r1_s_igual_a_menos_um_dispara_reset():
    # num = 1 -> s = -1 (< 0) -> reset para 0
    assert minSubArraySum([1, -2]) == -2


def test_r1_reset_em_meio_ao_array():
    # Sub-array de menor soma é o último elemento negativo
    assert minSubArraySum([1, 1, 1, -10]) == -10


# ---------------------------------------------------------------------------
# R1 — Caminho: max_sum atualizado por max(s, max_sum)
# ---------------------------------------------------------------------------

def test_r1_max_sum_atualizado_por_s_maior_que_anterior():
    # Soma máxima de -num acumulada: sub-array [-3, -4] gera s = 7
    assert minSubArraySum([-3, -4, 1]) == -7


def test_r1_max_sum_nao_atualizado_quando_s_menor():
    assert minSubArraySum([-5, 2, 2]) == -5




def test_r1_max_sum_zero_dispara_fallback_com_negativos():
    assert minSubArraySum([-1, -2, -3]) == -6




# ---------------------------------------------------------------------------
# R1 — Caminho: if max_sum == 0 verdadeiro e falso (valores-limite)
# ---------------------------------------------------------------------------

def test_r1_max_sum_diferente_de_zero_nao_usa_fallback():
    # max_sum > 0 -> fallback não é executado
    assert minSubArraySum([-2, -3]) == -5


def test_r1_max_sum_igual_a_zero_usa_fallback():
    assert minSubArraySum([2, -2]) == -2


# ---------------------------------------------------------------------------
# R1 — Caminho: retorno min_sum = -max_sum
# ---------------------------------------------------------------------------

def test_r1_retorno_negacao_de_max_sum():
    assert minSubArraySum([-7]) == -7




# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / de borda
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


def test_r1_float_aceito_retorna_valor_numerico():
    assert minSubArraySum([2.5, -1.0]) == -1.0


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import minSubArraySum






def test_r1_fallback_nao_ativado_quando_max_sum_positivo_com_negativos_na_lista():
    # max_sum > 0 por acumulado de -num -> sem fallback, resultado é -max_sum
    assert minSubArraySum([-4, 1]) == -4


def test_r1_fallback_escolhe_maior_entre_negacoes_com_zeros():
    # Todos elementos >= 0 -> fallback = max(-x) = 0
    assert minSubArraySum([0, 1, 2]) == -0 or minSubArraySum([0, 1, 2]) == 0


def test_r1_max_sum_zero_com_zeros_apenas_retorna_zero():
    assert minSubArraySum([0, 0]) == 0


def test_r1_resultado_negativo_nao_zero_quando_existe_acumulado_positivo():
    # Acumulado de -num: -(-3) = 3 -> max_sum = 3 -> retorno -3
    assert minSubArraySum([-3, 2]) == -3




def test_r1_pequeno_acumulado_positivo_vence_fallback():
    # s chega a 1 em [-1]; max_sum = 1 -> sem fallback -> retorna -1
    assert minSubArraySum([-1, 5]) == -1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import minSubArraySum


def test_r1_fallback_todos_zeros_retorna_zero_pelo_fallback():
    # s sempre 0, max_sum == 0 -> fallback max(-0) = 0 -> retorno -0 == 0
    assert minSubArraySum([0, 0, 0]) == 0


def test_r1_fallback_positivo_unico_retorna_positivo():
    # [7]: s=-7 -> 0; max_sum=0 -> fallback max(-7)=-7 -> retorno 7
    assert minSubArraySum([7]) == 7


def test_r1_fallback_todos_positivos_retorna_menor_positivo():
    # [5, 2, 9]: s sempre negativo -> reset; max_sum=0 -> fallback max(-5,-2,-9)=-2 -> retorno 2
    assert minSubArraySum([5, 2, 9]) == 2


def test_r1_fallback_sem_acumulado_positivo_com_zero_e_positivo():
    # [0, 4]: s=0 (sem reset), s=-4 -> 0; max_sum=0 -> fallback max(0,-4)=0 -> retorno 0
    assert minSubArraySum([0, 4]) == 0


def test_r1_sem_fallback_quando_acumulado_positivo_existe():
    # [-3, 2]: s=3 -> max_sum=3; s=1; max_sum=3 -> retorno -3 (sem fallback)
    assert minSubArraySum([-3, 2]) == -3


def test_r1_max_sum_inicial_nao_pode_ser_1_com_lista_so_positiva():
    # Se max_sum começasse em 1, o fallback não rodaria e o retorno seria -1.
    # Real: [4] -> fallback -> retorno 4
    assert minSubArraySum([4]) == 4
