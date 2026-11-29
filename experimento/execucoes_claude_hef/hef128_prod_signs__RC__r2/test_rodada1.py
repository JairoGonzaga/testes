import pytest
from alvo import prod_signs


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_misto_com_negativo():
    # [1,2,2,-4]: magnitudes somam 9, quantidade de negativos = 1 -> sinal -1
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_zero_presente():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_lista_vazia():
    assert prod_signs([]) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: `if not arr` (lista vazia / falsy) -> None
# ---------------------------------------------------------------------------

def test_r1_caminho_if_not_arr_lista_vazia_retorna_none():
    assert prod_signs([]) is None


def test_r1_caminho_if_not_arr_retorna_none_nao_zero():
    result = prod_signs([])
    assert result is None
    assert result != 0


def test_r1_caminho_if_not_arr_tupla_vazia_retorna_none():
    # `not arr` trata qualquer sequência vazia como falsy
    assert prod_signs(()) is None


def test_r1_caminho_if_not_arr_none_levanta_erro():
    # `not None` é True -> retorna None antes de qualquer outra operação
    assert prod_signs(None) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: `0 in arr` -> prod = 0 (qualquer zero zera o sinal)
# ---------------------------------------------------------------------------

def test_r1_caminho_zero_unico_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_caminho_zero_no_inicio_retorna_zero():
    assert prod_signs([0, 1, 2, 3]) == 0


def test_r1_caminho_zero_no_meio_retorna_zero():
    assert prod_signs([1, 0, -2]) == 0


def test_r1_caminho_zero_no_fim_retorna_zero():
    assert prod_signs([-1, -2, 0]) == 0


def test_r1_caminho_zero_com_multiplos_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_caminho_zero_com_negativos_ainda_zero():
    # zero anula o produto de sinais mesmo com quantidade ímpar de negativos
    assert prod_signs([0, -1, -2, -3]) == 0


def test_r1_caminho_zero_com_magnitudes_grandes_ainda_zero():
    assert prod_signs([0, 100, -100]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho: sem zero, sinal = (-1) ** qtd_negativos
# ---------------------------------------------------------------------------

def test_r1_caminho_sem_zero_sem_negativos_sinal_positivo():
    # 0 negativos -> (-1)**0 = 1 ; soma das magnitudes = 6
    assert prod_signs([1, 2, 3]) == 6


def test_r1_caminho_sem_zero_um_negativo_sinal_negativo():
    # 1 negativo -> (-1)**1 = -1 ; soma das magnitudes = 6
    assert prod_signs([1, 2, -3]) == -6


def test_r1_caminho_sem_zero_dois_negativos_sinal_positivo():
    # 2 negativos -> (-1)**2 = 1 ; soma das magnitudes = 10
    assert prod_signs([-1, 2, -3, 4]) == 10


def test_r1_caminho_sem_zero_tres_negativos_sinal_negativo():
    # 3 negativos -> (-1)**3 = -1 ; soma das magnitudes = 6
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_caminho_sem_zero_quatro_negativos_sinal_positivo():
    assert prod_signs([-1, -1, -1, -1]) == 4


def test_r1_caminho_sem_zero_todos_negativos_quantidade_impar():
    assert prod_signs([-5]) == -5


def test_r1_caminho_sem_zero_todos_negativos_quantidade_par():
    assert prod_signs([-5, -5]) == 10


def test_r1_caminho_sem_zero_um_elemento_positivo():
    assert prod_signs([7]) == 7


def test_r1_caminho_sem_zero_um_elemento_negativo():
    assert prod_signs([-7]) == -7


# ---------------------------------------------------------------------------
# R1 - Caminho: magnitudes (abs) e soma
# ---------------------------------------------------------------------------

def test_r1_magnitude_usa_valor_absoluto_negativos():
    # sem o abs a soma daria 0 + sinal; com abs a soma é 2+3=5, sinal + (2 negativos)
    assert prod_signs([-2, -3]) == 5


def test_r1_magnitude_soma_sem_perda_com_mistura():
    # soma abs = 1+2+3+4 = 10, 1 negativo -> -10
    assert prod_signs([1, -2, 3, -4, 0 + 0 if False else 0]) == 0  # zero presente


def test_r1_magnitude_soma_com_mistura_sem_zero():
    # soma abs = 1+2+3+4 = 10, 2 negativos -> +10
    assert prod_signs([1, -2, 3, -4]) == 10


def test_r1_magnitude_soma_com_repetidos():
    # soma abs = 2+2+2+4 = 10, 1 negativo -> -10
    assert prod_signs([2, 2, 2, -4]) == -10


# ---------------------------------------------------------------------------
# R1 - Valores-limite de inteiros
# ---------------------------------------------------------------------------

def test_r1_limite_um_positivo_minimo():
    assert prod_signs([1]) == 1


def test_r1_limite_um_negativo_minimo():
    assert prod_signs([-1]) == -1


def test_r1_limite_menos_um_e_zero_adjacentes():
    # -1 e 0 juntos: zero domina
    assert prod_signs([-1, 0]) == 0


def test_r1_limite_um_e_zero_adjacentes():
    assert prod_signs([1, 0]) == 0


def test_r1_limite_grandes_valores_positivos():
    assert prod_signs([10**6, 10**6]) == 2 * 10**6


def test_r1_limite_grandes_valores_negativos_um():
    assert prod_signs([-(10**6)]) == -(10**6)


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos não inteiros (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_tipo_float_sem_zero_mantem_comportamento():
    # abs(float) e (x < 0) funcionam para float
    assert prod_signs([1.5, -2.5]) == -4.0


def test_r1_tipo_float_com_zero_retorna_zero():
    assert prod_signs([0.0, 1.5]) == 0


def test_r1_tipo_bool_true_false_comportamento_atual():
    # True==1, False==0 -> False é zero
    assert prod_signs([True, False]) == 0


def test_r1_tipo_string_levanta_erro():
    # abs('a') não é suportado; a função falha ao calcular a soma
    with pytest.raises(TypeError):
        prod_signs(["a", "b"])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import prod_signs


def test_r1_zero_presente_soma_grande_retorna_zero_exato():
    # Com a mutação (0 -> 1), o retorno seria 1 * 100 = 100
    assert prod_signs([0, 100]) == 0


def test_r1_zero_presente_com_muitos_elementos_retorna_zero_exato():
    # Com a mutação, o retorno seria 1 * (1+2+3+4+5) = 15
    assert prod_signs([1, 2, 3, 4, 5, 0]) == 0


def test_r1_zero_presente_com_negativos_retorna_zero_exato():
    # Com a mutação, o retorno seria (-1)**2 * (2+3+4) = 9 (ou similar, nunca 0)
    assert prod_signs([-2, -3, 0, -4]) == 0


def test_r1_zero_presente_nao_depende_da_soma_das_magnitudes():
    # Soma das magnitudes = 2 + 2 = 4; mutação produziria 4
    assert prod_signs([2, 0, 2]) == 0


def test_r1_zero_unico_com_outro_valor_grande_retorna_zero_exato():
    assert prod_signs([0, -999]) == 0
