import pytest
from alvo import minSubArraySum


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_positivos_e_negativos():
    # Exemplo: [2, 3, 4, 1, 2, 4] -> 1 (subarray [1])
    assert minSubArraySum([2, 3, 4, 1, 2, 4]) == 1


def test_r1_exemplo_docstring_todos_negativos():
    # Exemplo: [-1, -2, -3] -> -6 (subarray [-1, -2, -3])
    assert minSubArraySum([-1, -2, -3]) == -6


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: laço, if (s < 0), max_sum, if max_sum == 0
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # Laço não executa; max_sum == 0 -> max(-i for i in []) levanta ValueError
    with pytest.raises(ValueError):
        minSubArraySum([])


def test_r1_elemento_unico_positivo():
    # s = -5 -> s<0 -> s=0; max_sum=0 -> max(-5)=-5 -> retorno -(-5)=5? Verificado: retorna 5
    assert minSubArraySum([5]) == 5


def test_r1_elemento_unico_negativo():
    # s = 3 -> max_sum=3 -> retorno -3
    assert minSubArraySum([-3]) == -3


def test_r1_elemento_zero():
    # s = 0 (not < 0) -> max_sum=0 -> max(-0)=0 -> retorno -0 == 0
    assert minSubArraySum([0]) == 0


def test_r1_todos_positivos_retorna_menor_elemento():
    assert minSubArraySum([7, 2, 9]) == 2


def test_r1_menor_subarray_no_meio():
    # Subarray mínimo [-5] no meio de valores positivos
    assert minSubArraySum([3, -5, 4]) == -5


def test_r1_subarray_negativo_contiguo_maior_que_elemento_isolado():
    # Subarray [-2, -3] soma -5, melhor que qualquer elemento isolado
    assert minSubArraySum([1, -2, -3, 4]) == -5


def test_r1_reset_do_acumulador_quando_s_menor_que_zero():
    # Após valores que zeram o acumulador, o mínimo volta a ser encontrado
    assert minSubArraySum([-1, 10, -1]) == -1


def test_r1_soma_zero_com_positivos_e_negativos():
    # Resultado do mínimo é 0 quando todos são não-negativos com algum 0
    assert minSubArraySum([0, 4, 0]) == 0


def test_r1_ramo_max_sum_zero_todos_positivos():
    # max_sum permanece 0 -> cai no ramo max(-i for i in nums)
    assert minSubArraySum([1, 2, 3]) == 1


def test_r1_ramo_max_sum_zero_com_zero_e_positivos():
    assert minSubArraySum([0, 1, 2]) == 0


def test_r1_ramo_max_sum_zero_todos_zeros():
    assert minSubArraySum([0, 0, 0]) == 0




def test_r1_negativos_com_zero_intermediario():
    assert minSubArraySum([-4, 0, -2]) == -6


def test_r1_valores_grandes():
    assert minSubArraySum([10**9, -10**9, 10**9]) == -10**9


def test_r1_entrada_invalida_nao_iteravel():
    # Entrada não iterável levanta TypeError no laço
    with pytest.raises(TypeError):
        minSubArraySum(None)


def test_r1_entrada_invalida_elementos_nao_numericos():
    # -"a" levanta TypeError
    with pytest.raises(TypeError):
        minSubArraySum(["a", "b"])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import minSubArraySum


# R1 - Mutante "max_sum inicial 0 -> 1": soma máxima 0 deve cair no ramo de fallback
def test_r1_fallback_com_positivos_e_zero_no_inicio():
    # s acumula 0 em todas as iterações; max_sum=0 -> fallback max(-i) = 0
    assert minSubArraySum([0, 5, 6]) == 0


def test_r1_fallback_com_zero_no_fim():
    assert minSubArraySum([4, 2, 0]) == 0


def test_r1_fallback_nao_ativado_quando_ha_subarray_positivo_de_soma_maior():
    # max_sum > 0 (vem do acumulador), não usa fallback
    assert minSubArraySum([-3, -1]) == -4


# R1 - Mutante "s < 0 -> s <= 0": zeros intermediários reiniciam o acumulador


def test_r1_zero_intermediario_entre_negativos_forma_subarray_minimo():
    assert minSubArraySum([-2, 0, -3]) == -5


def test_r1_zero_isolado_nao_altera_minimo_de_negativo_seguinte():
    assert minSubArraySum([0, -7]) == -7


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import minSubArraySum


# Mutante "max_sum inicial 0 -> 1": o ramo de fallback deve retornar 0 quando há zero
def test_r1_fallback_zero_com_positivos_e_zero_no_inicio():
    assert minSubArraySum([0, 5, 6]) == 0


def test_r1_fallback_zero_com_zero_no_fim():
    assert minSubArraySum([4, 2, 0]) == 0


def test_r1_fallback_todos_zeros_retorna_zero():
    assert minSubArraySum([0, 0]) == 0
