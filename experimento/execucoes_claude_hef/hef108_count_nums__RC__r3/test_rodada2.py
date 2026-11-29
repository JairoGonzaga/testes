import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (casos canônicos)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_negativo_com_dezenas():
    # -1 -> soma -1 (não conta); 11 -> soma 2 (conta); -11 -> soma -1+1=0 (não conta)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_todos_positivos():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminho `if n < 0` (ramo negativo de digits_sum)
# ---------------------------------------------------------------------------

def test_r1_negativo_de_um_digito_soma_negativa_nao_conta():
    # digits_sum(-1): n=[1], n[0]=-1, soma=-1 -> não > 0
    assert count_nums([-1]) == 0


def test_r1_negativo_soma_positiva_conta():
    # -123 -> dígitos [-1, 2, 3] -> soma 4 > 0
    assert count_nums([-123]) == 1


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> [-1, 1] -> soma 0 (limite: não é > 0)
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_um_conta():
    # -10 -> [-1, 0] -> soma -1 (não conta); -12 -> [-1, 2] -> soma 1 (conta)
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_menos_um_nao_conta():
    # -10 -> [-1, 0] -> soma -1
    assert count_nums([-10]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho sem negativo (n >= 0, ramo else implícito do if)
# ---------------------------------------------------------------------------

def test_r1_zero_nao_conta():
    # digits_sum(0): [0], soma 0 -> não > 0
    assert count_nums([0]) == 0


def test_r1_positivo_um_digito_conta():
    assert count_nums([1]) == 1


def test_r1_positivo_soma_zero_impossivel_mas_limite_um_conta():
    # Menor soma positiva possível para um inteiro não negativo com dígitos: 1
    assert count_nums([10]) == 1


def test_r1_positivo_multiplos_digitos():
    # 99 -> 18 ; 100 -> 1 ; ambos > 0
    assert count_nums([99, 100]) == 2


# ---------------------------------------------------------------------------
# R1 — Laço/filtro: contagem de elementos com soma > 0
# ---------------------------------------------------------------------------

def test_r1_mistura_conta_apenas_somas_positivas():
    # [-1, 11, -11, 0, 5, -123]
    # -1 -> -1 (não); 11 -> 2 (sim); -11 -> 0 (não); 0 -> 0 (não);
    # 5 -> 5 (sim); -123 -> 4 (sim)
    assert count_nums([-1, 11, -11, 0, 5, -123]) == 3


def test_r1_todos_negativos_com_soma_nao_positiva():
    assert count_nums([-1, -2, -10, -11]) == 0


def test_r1_todos_negativos_com_soma_positiva():
    assert count_nums([-12, -123, -19]) == 3


def test_r1_preserva_contagem_com_repeticao():
    assert count_nums([5, 5, 5]) == 3


def test_r1_lista_com_um_elemento_que_nao_conta():
    assert count_nums([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Valores-limite de magnitude
# ---------------------------------------------------------------------------

def test_r1_inteiro_grande_positivo():
    # 9999999999 -> 90 > 0
    assert count_nums([9999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_positiva():
    # -9999999999 -> [-9, 9,...,9] -> -9 + 9*9 = 72 > 0
    assert count_nums([-9999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_nao_positiva():
    # -1000000000 -> [-1, 0,...,0] -> -1 (não conta)
    assert count_nums([-1000000000]) == 0


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_iteravel_lanca_typeerror():
    with pytest.raises(TypeError):
        count_nums(None)


def test_r1_elemento_nao_inteiro_lanca_erro():
    # float: str(1.5) -> '1.5' -> int('.') falha com ValueError
    with pytest.raises(ValueError):
        count_nums([1.5])




def test_r1_elemento_none_lanca_typeerror():
    # None < 0 -> TypeError na comparação
    with pytest.raises(TypeError):
        count_nums([None])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Limite exato da comparação `soma > 0` (sensível a 0 vs 1 e a 1 vs 0)
# ---------------------------------------------------------------------------

def test_r1_limite_soma_zero_positivo_nao_conta_com_multiplos_elementos():
    # Soma 0 para 0, -11 e 11-11 não deve ser contada; apenas 1 conta
    assert count_nums([0, 1, -11, 0]) == 1


def test_r1_limite_soma_um_positiva_conta_isoladamente():
    # Soma exatamente 1 deve contar (se o limite fosse > 1, falharia)
    assert count_nums([1, 10, 100]) == 3




def test_r1_limite_soma_zero_nao_conta_em_lista_so_de_zeros():
    assert count_nums([0, 0, 0]) == 0


def test_r1_limite_soma_menos_um_nao_conta_em_lista_com_positivo_um():
    # -10 -> soma -1 (não conta); 1 -> soma 1 (conta)
    assert count_nums([-10, 1]) == 1


# ---------------------------------------------------------------------------
# R1 — Aplicação do sinal ao primeiro dígito (sensível a `*` vs `/`)
# ---------------------------------------------------------------------------

def test_r1_sinal_aplicado_ao_primeiro_digito_negativo_sem_dezena():
    # -5 -> [-5] -> soma -5 (não conta); se o sinal não fosse aplicado, contaria
    assert count_nums([-5]) == 0


def test_r1_sinal_aplicado_ao_primeiro_digito_com_resto_positivo():
    # -91 -> [-9, 1] -> soma -8 (não conta)
    assert count_nums([-91]) == 0


def test_r1_sinal_aplicado_primeiro_digito_grande_soma_positiva():
    # -901 -> [-9, 0, 1] -> soma -8 (não conta); -199 -> [-1, 9, 9] -> 17 (conta)
    assert count_nums([-901, -199]) == 1


def test_r1_sinal_primeiro_digito_zero_negativo_nao_altera_soma():
    # -0 é 0; -10 -> [-1, 0] -> -1 (não conta); -20 -> [-2, 0] -> -2 (não conta)
    assert count_nums([-10, -20]) == 0


def test_r1_sinal_primeiro_digito_negativo_valor_exato_soma_dois():
    # -21 -> [-2, 1] -> soma -1 (não conta); -31 -> [-3, 1] -> -2 (não conta)
    assert count_nums([-21, -31]) == 0


def test_r1_sinal_primeiro_digito_negativo_soma_exata_um_conta():
    # -111 -> [-1, 1, 1] -> soma 1 (conta)
    assert count_nums([-111]) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Limite `soma > 0`: a soma exatamente 0 não pode contar, soma 1 deve contar
# (sensível à mutação de literal 0 -> 1 no filtro)
# ---------------------------------------------------------------------------

def test_r1_limite_zero_sozinho_nao_conta_com_um_contando():
    # 0 -> soma 0 (não conta); 1 -> soma 1 (conta)
    assert count_nums([0, 1]) == 1


def test_r1_limite_soma_zero_negativa_nao_conta_com_um_contando():
    # -11 -> [-1, 1] -> soma 0 (não conta); 2 -> soma 2 (conta)
    assert count_nums([-11, 2]) == 1


def test_r1_limite_soma_um_negativa_conta_isoladamente():
    # -12 -> [-1, 2] -> soma 1 (conta)
    assert count_nums([-12]) == 1


def test_r1_limite_soma_um_negativa_com_dois_nao_contaveis():
    # -12 -> soma 1 (conta); -21 -> soma -1 (não); -30 -> soma -3 (não)
    assert count_nums([-12, -21, -30]) == 1


def test_r1_limite_mistura_soma_zero_e_um_positivos():
    # 10 -> soma 1 (conta); 11 -> soma 2 (conta); 0 -> soma 0 (não); 20 -> soma 2 (conta)
    assert count_nums([10, 11, 0, 20]) == 3


# ---------------------------------------------------------------------------
# R1 — Sinal aplicado ao primeiro dígito via `* neg` (sensível à troca de `*` por `/`)
# ---------------------------------------------------------------------------

def test_r1_sinal_primeiro_digito_negativo_soma_exata_zero_nao_conta():
    # -1 -> [-1] -> soma -1 (não conta); -2 -> [-2] -> soma -2 (não conta)
    assert count_nums([-1, -2]) == 0


def test_r1_sinal_primeiro_digito_negativo_com_resto_positivo_grande():
    # -19 -> [-1, 9] -> soma 8 (conta); -55 -> [-5, 5] -> soma 0 (não conta)
    assert count_nums([-19, -55]) == 1


def test_r1_sinal_primeiro_digito_negativo_nao_se_torna_positivo_com_resto():
    # -91 -> [-9, 1] -> soma -8 (não conta); -90 -> [-9, 0] -> soma -9 (não conta)
    assert count_nums([-91, -90]) == 0


def test_r1_sinal_primeiro_digito_negativo_tres_digitos_conta():
    # -199 -> [-1, 9, 9] -> soma 17 (conta); -901 -> [-9, 0, 1] -> soma -8 (não)
    assert count_nums([-199, -901]) == 1


def test_r1_sinal_primeiro_digito_negativo_isolado_unidade_nao_conta():
    # -7 -> [-7] -> soma -7 (não conta)
    assert count_nums([-7]) == 0
