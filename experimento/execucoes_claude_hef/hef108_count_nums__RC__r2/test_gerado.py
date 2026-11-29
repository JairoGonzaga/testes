import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_com_negativo_e_onze():
    # -1 -> soma -1 (não > 0); 11 -> 2 (> 0); -11 -> -1 + 1 = 0 (não > 0)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_todos_positivos_de_um_digito():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminhos de digits_sum: n >= 0 (ramo sem inversão de sinal)
# ---------------------------------------------------------------------------

def test_r1_zero_tem_soma_zero_e_nao_conta():
    # digits_sum(0) = 0 -> não > 0
    assert count_nums([0]) == 0


def test_r1_zero_nao_conta_mas_positivo_conta():
    assert count_nums([0, 1]) == 1


def test_r1_positivo_um_digito_limite_inferior_conta():
    # 1 é o menor inteiro positivo com soma > 0
    assert count_nums([1]) == 1


def test_r1_positivo_multidigito_soma_maior_que_zero():
    # 123 -> 1+2+3 = 6 > 0
    assert count_nums([123]) == 1


def test_r1_positivo_com_zeros_internos_conta():
    # 1001 -> 1+0+0+1 = 2 > 0
    assert count_nums([1001]) == 1


# ---------------------------------------------------------------------------
# R1 — Caminhos de digits_sum: n < 0 (ramo com inversão de sinal)
# ---------------------------------------------------------------------------

def test_r1_negativo_um_digito_nao_conta():
    # -1 -> primeiro dígito -1 -> soma -1
    assert count_nums([-1]) == 0


def test_r1_negativo_menos_dois_digitos_soma_positiva_conta():
    # -12 -> -1 + 2 = 1 > 0
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> -1 + 1 = 0 (limite: não > 0)
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_negativa_nao_conta():
    # -123 -> -1 + 2 + 3 = 4 > 0 (conta)
    # -19 -> -1 + 9 = 8 > 0 (conta)
    # -21 -> -2 + 1 = -1 (não conta)
    assert count_nums([-21]) == 0


def test_r1_negativo_multidigito_soma_positiva_conta():
    # -123 -> -1 + 2 + 3 = 4
    assert count_nums([-123]) == 1


def test_r1_negativo_primeiro_digito_zero_soma_do_resto():
    # -102 -> -1 + 0 + 2 = 1 > 0 (primeiro dígito é o 1 com sinal)
    assert count_nums([-102]) == 1


def test_r1_negativo_com_zero_como_primeiro_digito_nao_ocorre_mas_menos_zero():
    # -0 é 0 em Python; cai no ramo n >= 0 e soma 0
    assert count_nums([-0]) == 0


# ---------------------------------------------------------------------------
# R1 — Comparação "x > 0" no filter (limites)
# ---------------------------------------------------------------------------

def test_r1_filtro_soma_exatamente_um_conta():
    assert count_nums([1]) == 1


def test_r1_filtro_soma_exatamente_zero_nao_conta():
    assert count_nums([0, -11, -10]) == 0
    # -10 -> -1 + 0 = -1 (não conta); -11 -> 0 (não conta); 0 -> 0 (não conta)


def test_r1_filtro_soma_menos_um_nao_conta():
    assert count_nums([-2, -10]) == 0
    # -2 -> -2 ; -10 -> -1 + 0 = -1


# ---------------------------------------------------------------------------
# R1 — Laço de list comprehension / filter: mistura e agregação
# ---------------------------------------------------------------------------

def test_r1_lista_mista_conta_apenas_somas_positivas():
    # 1 (+), -1 (-), 11 (+), -11 (0), 123 (+), -123 (+)
    assert count_nums([1, -1, 11, -11, 123, -123]) == 4


def test_r1_lista_so_negativos_que_nao_contam():
    assert count_nums([-1, -2, -3]) == 0


def test_r1_lista_so_positivos_todos_contam():
    assert count_nums([5, 10, 100]) == 3


def test_r1_elementos_repetidos_sao_contados_individualmente():
    assert count_nums([7, 7, 7]) == 3


def test_r1_lista_com_um_elemento_negativo_que_conta():
    assert count_nums([-19]) == 1


# ---------------------------------------------------------------------------
# R1 — Entradas de tamanho/magnitude maiores (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_inteiro_grande_positivo():
    # 999999999 -> 9*9 = 81 > 0
    assert count_nums([999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_positiva():
    # -999999999 -> -9 + 8*9 = 63 > 0
    assert count_nums([-999999999]) == 1


def test_r1_inteiro_grande_negativo_soma_nao_positiva():
    # -100000000 -> -1 + 0 = -1 (não conta)
    assert count_nums([-100000000]) == 0


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_nums(None)


def test_r1_elemento_float_levanta_valueerror():
    # str(1.5) inclui "." que não converte em int -> ValueError
    with pytest.raises(ValueError):
        count_nums([1.5])




def test_r1_elemento_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_nums([None])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Inversão de sinal do primeiro dígito (fronteira soma == 0 / == 1 / == -1)
# ---------------------------------------------------------------------------

def test_r1_negativo_soma_um_exatamente_conta():
    # -21 -> -2 + 1 = -1 (não conta); -12 -> -1 + 2 = 1 (conta, fronteira inferior)
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_menos_um_nao_conta():
    # -21 -> -2 + 1 = -1 (fronteira superior do não-conta)
    assert count_nums([-21]) == 0


def test_r1_negativo_soma_zero_fronteira_nao_conta():
    # -11 -> -1 + 1 = 0
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_zero_com_digitos_maiores_nao_conta():
    # -22 -> -2 + 2 = 0
    assert count_nums([-22]) == 0


def test_r1_negativo_soma_zero_com_tres_digitos_nao_conta():
    # -121 -> -1 + 2 + 1 = 2 (conta); -112 -> -1 + 1 + 2 = 2 (conta)
    # -1 + 0 + 1 = 0 -> -101 (não conta)
    assert count_nums([-101]) == 0


def test_r1_negativo_com_primeiro_digito_grande_soma_negativa_nao_conta():
    # -9 -> -9 (não conta); -91 -> -9 + 1 = -8 (não conta)
    assert count_nums([-9, -91]) == 0


def test_r1_negativo_primeiro_digito_grande_compensado_conta():
    # -91 -> -9 + 1 = -8 (não conta); -99 -> -9 + 9 = 0 (não conta)
    # -199 -> -1 + 9 + 9 = 17 (conta)
    assert count_nums([-199]) == 1


def test_r1_negativo_primeiro_digito_nove_soma_positiva_conta():
    # -91 deve ser não-conta; -9 9 1 com soma: -9 + 9 + 1 = 1 (conta)
    assert count_nums([-991]) == 1


def test_r1_negativo_soma_limite_um_com_multiplos_elementos():
    # -12 (+1, conta), -21 (-1, não conta), -11 (0, não conta)
    assert count_nums([-12, -21, -11]) == 1


# ---------------------------------------------------------------------------
# R1 — Multiplicação do primeiro dígito pelo sinal (sensível a * vs /)
# ---------------------------------------------------------------------------

def test_r1_negativo_primeiro_digito_dois_com_resto_positivo_conta():
    # -2 5 -> -2 + 5 = 3 (conta); com "/" daria 2/-1 = -2.0 + 5 = 3.0 (ainda conta)
    # -29 -> -2 + 9 = 7 (conta)
    assert count_nums([-29]) == 1


def test_r1_negativo_primeiro_digito_dois_soma_negativa_nao_conta():
    # -2 1 -> -2 + 1 = -1 (não conta)
    assert count_nums([-21]) == 0


def test_r1_negativo_primeiro_digito_dez_vezes_nao_conta_na_soma():
    # -9 9 -> -9 + 9 = 0 (não conta)
    assert count_nums([-99]) == 0


def test_r1_negativo_multiplicacao_nao_e_divisao_soma_exata():
    # Com "*": -3 + 4 = 1 (conta). Com "/": -3/-1 = 3.0? Na verdade 3/-1 = -3.0 => -3.0 + 4 = 1.0
    # Ajustado: -34 -> -3 + 4 = 1 (conta). -7 -> -7 (não conta).
    assert count_nums([-34, -7]) == 1


def test_r1_negativo_primeiro_digito_maior_que_resto_nao_conta():
    # -5 2 -> -5 + 2 = -3 (não conta)
    assert count_nums([-52]) == 0


def test_r1_negativo_primeiro_digito_menor_que_resto_conta():
    # -1 9 -> -1 + 9 = 8 (conta)
    assert count_nums([-19]) == 1


def test_r1_negativo_resultado_nao_inteiro_nao_ocorre():
    # Com "*", o resultado de count_nums é sempre int-compatível.
    # -18 -> -1 + 8 = 7 (conta)
    assert count_nums([-18]) == 1


def test_r1_negativo_tres_digitos_sinal_so_no_primeiro():
    # -305 -> -3 + 0 + 5 = 2 (conta). Se o sinal fosse aplicado a outros dígitos,
    # a soma mudaria; o teste fixa que só o primeiro dígito é negativo.
    assert count_nums([-305]) == 1


def test_r1_negativo_tres_digitos_soma_negativa_nao_conta():
    # -308 -> -3 + 0 + 8 = 5 (conta); -119 -> -1 + 1 + 9 = 9 (conta)
    # -301 -> -3 + 0 + 1 = -2 (não conta)
    assert count_nums([-301]) == 0


def test_r1_negativo_primeiro_digito_um_resto_grande_conta():
    # -1 0 0 0 9 -> -1 + 9 = 8 (conta)
    assert count_nums([-10009]) == 1


def test_r1_negativo_multiplos_com_sinais_misturados_fronteiras():
    # -11 (0, não), -12 (1, conta), -21 (-1, não), 1 (1, conta), 0 (0, não)
    assert count_nums([-11, -12, -21, 1, 0]) == 2


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Linha 15 (0 -> 1): fronteira do ramo n < 0 com n == 0
# Se a comparação ou a constante mudar, o zero passaria a ser tratado
# como negativo (ou o contrário), alterando a soma.
# ---------------------------------------------------------------------------

def test_r1_zero_isolado_nao_entra_no_ramo_negativo():
    # 0 -> soma 0 (não conta). Com a mutação, o ramo negativo mexeria no sinal.
    assert count_nums([0, 0, 0]) == 0


def test_r1_zero_e_positivo_de_um_digito_contagem_exata():
    # 0 não conta; 1 conta; 0 não conta -> 1
    assert count_nums([0, 1, 0]) == 1


def test_r1_zero_com_negativos_proximos_da_fronteira():
    # -10 -> -1 + 0 = -1 (não conta); 0 -> 0 (não conta); -1 -> -1 (não conta)
    assert count_nums([-10, 0, -1]) == 0


def test_r1_zero_nao_negativo_com_entrada_mista():
    # 0 (não), -10 (não), 10 -> 1 (conta)
    assert count_nums([0, -10, 10]) == 1


# ---------------------------------------------------------------------------
# R1 — Linha 17 (* -> /): uso de neg sobre o primeiro dígito
# Sob "/", n[0] / neg passa a ser float; a soma resultante deve ser
# comparada corretamente com > 0 e o contador deve refletir isso.
# ---------------------------------------------------------------------------

def test_r1_primeiro_digito_negativo_um_mais_resto_nove_conta():
    # -19 -> -1 + 9 = 8 (conta). Sob "/": -1 / -1 = 1.0, soma 10.0 (ainda conta)
    # Este caso fixa o valor exato do primeiro dígito multiplicado por neg.
    assert count_nums([-19]) == 1


def test_r1_primeiro_digito_negativo_nove_resto_nove_nao_conta():
    # -99 -> -9 + 9 = 0 (não conta). Sob "/": 9/-1 = -9.0, mesma soma 0.0.
    assert count_nums([-99]) == 0


def test_r1_primeiro_digito_negativo_nove_resto_dez_conta():
    # -919 -> -9 + 1 + 9 = 1 (conta). Teste sensível à magnitude do primeiro dígito.
    assert count_nums([-919]) == 1


def test_r1_primeiro_digito_negativo_grande_nao_compensado_nao_conta():
    # -91 -> -9 + 1 = -8 (não conta). Sob "/", -8 também: soma negativa.
    assert count_nums([-91]) == 0


def test_r1_primeiro_digito_negativo_soma_limite_um_conta():
    # -21 -> -2 + 1 = -1 (não conta); -12 -> -1 + 2 = 1 (conta).
    # Verifica a fronteira exata da soma após multiplicação por neg.
    assert count_nums([-21, -12]) == 1


def test_r1_primeiro_digito_negativo_multiplos_valores_contagem_exata():
    # -11 (0, não), -12 (1, conta), -13 (2, conta), -29 (7, conta), -2 (-2, não)
    assert count_nums([-11, -12, -13, -29, -2]) == 3


def test_r1_primeiro_digito_negativo_com_zero_no_meio_fixa_sinal_so_no_primeiro():
    # -909 -> -9 + 0 + 9 = 0 (não conta).
    # Se "/" ou "*" fossem aplicados a outros dígitos, o resultado mudaria.
    assert count_nums([-909]) == 0


def test_r1_primeiro_digito_negativo_quatro_digitos_soma_exata():
    # -1234 -> -1 + 2 + 3 + 4 = 8 (conta)
    assert count_nums([-1234]) == 1


def test_r1_primeiro_digito_negativo_cinco_digitos_soma_exata():
    # -91111 -> -9 + 1 + 1 + 1 + 1 = -5 (não conta)
    assert count_nums([-91111]) == 0
