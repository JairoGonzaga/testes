import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (input/output samples)
# ---------------------------------------------------------------------------

def test_r1_exemplo_intervalos_adjacentes_tocam_em_um_ponto_retorna_no():
    # intersecção = [2, 2], comprimento 0 -> não é primo
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_exemplo_intersecao_negativa_cruza_zero_retorna_no():
    # intersecção = [0, 1], comprimento 1 -> não é primo
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_exemplo_intersecao_com_comprimento_primo_retorna_yes():
    # intersecção = [-3, -1], comprimento 2 -> primo
    assert intersection((-3, -1), (-5, 5)) == "YES"


def test_r1_exemplo_docstring_intervalos_1_3_e_2_4_retorna_no():
    # intersecção = [2, 3], comprimento 1 -> não é primo
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Comprimento primo -> "YES"
# ---------------------------------------------------------------------------

def test_r1_comprimento_2_primo_menor_primo_retorna_yes():
    assert intersection((0, 2), (0, 5)) == "YES"


def test_r1_comprimento_3_primo_retorna_yes():
    assert intersection((0, 3), (0, 10)) == "YES"


def test_r1_comprimento_5_primo_retorna_yes():
    assert intersection((0, 5), (-2, 9)) == "YES"


def test_r1_comprimento_7_primo_retorna_yes():
    assert intersection((10, 17), (5, 20)) == "YES"


def test_r1_comprimento_13_primo_retorna_yes():
    assert intersection((0, 13), (0, 13)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Comprimento não primo -> "NO"
# ---------------------------------------------------------------------------

def test_r1_comprimento_4_composto_retorna_no():
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_comprimento_6_composto_retorna_no():
    assert intersection((0, 6), (-1, 6)) == "NO"


def test_r1_comprimento_9_composto_retorna_no():
    assert intersection((0, 9), (0, 9)) == "NO"


def test_r1_comprimento_15_composto_retorna_no():
    assert intersection((0, 15), (0, 20)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Comprimento 1 (is_prime(1) == False) -> "NO"
# ---------------------------------------------------------------------------

def test_r1_comprimento_1_nao_e_primo_retorna_no():
    assert intersection((0, 1), (0, 5)) == "NO"


def test_r1_comprimento_1_intervalos_identicos_unitarios_retorna_no():
    assert intersection((4, 5), (4, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Comprimento 0 (intervalos se tocam em um ponto) -> "NO"
# ---------------------------------------------------------------------------

def test_r1_comprimento_0_toque_em_ponto_direita_retorna_no():
    assert intersection((0, 2), (2, 5)) == "NO"


def test_r1_comprimento_0_toque_em_ponto_esquerda_retorna_no():
    assert intersection((2, 5), (0, 2)) == "NO"


def test_r1_comprimento_0_ponto_degenerado_retorna_no():
    assert intersection((3, 3), (3, 3)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Intervalos disjuntos (length < 0) -> "NO"
# ---------------------------------------------------------------------------

def test_r1_intervalos_disjuntos_a_esquerda_retorna_no():
    assert intersection((0, 2), (5, 10)) == "NO"


def test_r1_intervalos_disjuntos_a_direita_retorna_no():
    assert intersection((5, 10), (0, 2)) == "NO"


def test_r1_intervalos_disjuntos_negativos_retorna_no():
    assert intersection((-10, -5), (-3, 0)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Simetria da intersecção (ordem dos argumentos)
# ---------------------------------------------------------------------------

def test_r1_simetria_ordem_dos_intervalos_nao_altera_resultado_yes():
    assert intersection((0, 5), (-2, 9)) == intersection((-2, 9), (0, 5)) == "YES"


def test_r1_simetria_ordem_dos_intervalos_nao_altera_resultado_no():
    assert intersection((0, 4), (0, 10)) == intersection((0, 10), (0, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Intervalo contido em outro
# ---------------------------------------------------------------------------

def test_r1_intervalo_contido_no_outro_comprimento_primo_retorna_yes():
    # intersecção = (2, 5), comprimento 3 -> primo
    assert intersection((2, 5), (0, 10)) == "YES"


def test_r1_intervalo_contido_no_outro_comprimento_composto_retorna_no():
    # intersecção = (0, 4), comprimento 4 -> composto
    assert intersection((0, 4), (-5, 10)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Valores negativos e mistos
# ---------------------------------------------------------------------------

def test_r1_intervalos_totalmente_negativos_comprimento_primo_retorna_yes():
    assert intersection((-10, -3), (-8, -1)) == "YES"  # [-8,-3] -> 5


def test_r1_intervalos_cruzando_zero_comprimento_composto_retorna_no():
    assert intersection((-2, 2), (-2, 2)) == "NO"  # comprimento 4


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import intersection


# R1 — Comprimentos primos grandes entram no laço de verificação de primalidade
def test_r1_comprimento_11_primo_com_laco_completo_retorna_yes():
    assert intersection((0, 11), (0, 20)) == "YES"


def test_r1_comprimento_17_primo_com_laco_completo_retorna_yes():
    assert intersection((0, 17), (-3, 30)) == "YES"


def test_r1_comprimento_97_primo_grande_retorna_yes():
    assert intersection((0, 97), (0, 100)) == "YES"


# R1 — Comprimentos compostos que são quadrados perfeitos (divisor no meio do laço)
def test_r1_comprimento_25_composto_quadrado_retorna_no():
    assert intersection((0, 25), (0, 30)) == "NO"


def test_r1_comprimento_49_composto_quadrado_retorna_no():
    assert intersection((0, 49), (0, 50)) == "NO"


# R1 — Comprimento 2 é o único primo par (caminho de retorno direto de is_prime)
def test_r1_comprimento_2_unico_primo_par_retorna_yes():
    assert intersection((5, 7), (0, 100)) == "YES"


def test_r1_comprimento_2_negativo_retorna_yes():
    assert intersection((-7, -5), (-10, 0)) == "YES"


# R1 — Comprimento 0 nunca é tratado como primo (fronteira da comparação length > 0)
def test_r1_comprimento_0_negativo_limite_retorna_no():
    assert intersection((0, 0), (0, 0)) == "NO"


def test_r1_comprimento_0_limite_com_extremos_distintos_retorna_no():
    assert intersection((-4, 2), (2, 9)) == "NO"


# R1 — Comprimento 1 não é primo mesmo com intervalos maiores
def test_r1_comprimento_1_intervalos_longos_retorna_no():
    assert intersection((0, 100), (99, 200)) == "NO"


# R1 — Comprimento primo com intervalo totalmente negativo grande
def test_r1_comprimento_19_primo_negativo_retorna_yes():
    assert intersection((-30, -11), (-40, -5)) == "YES"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import intersection


# R1 — Primos ímpares menores que o menor divisor candidato a partir de 2 (exercita range(2, num))
def test_r1_comprimento_3_primo_minimo_impar_retorna_yes():
    assert intersection((0, 3), (0, 3)) == "YES"


def test_r1_comprimento_5_primo_impar_retorna_yes_com_laco():
    assert intersection((1, 6), (0, 10)) == "YES"


def test_r1_comprimento_23_primo_retorna_yes_com_laco():
    assert intersection((0, 23), (-1, 30)) == "YES"


# R1 — Compostos ímpares pequenos (divisor 3 é encontrado no laço)
def test_r1_comprimento_9_composto_impar_divisor_3_retorna_no():
    assert intersection((0, 9), (0, 20)) == "NO"


def test_r1_comprimento_21_composto_impar_retorna_no():
    assert intersection((0, 21), (0, 30)) == "NO"


# R1 — Fronteira length == 0 com intervalos que se tocam em ponto negativo
def test_r1_comprimento_0_toque_em_ponto_negativo_retorna_no():
    assert intersection((-5, -3), (-3, -1)) == "NO"


# R1 — Fronteira length == 1 vs. primo mínimo 2
def test_r1_comprimento_1_seguido_de_primo_2_no_mesmo_par_retorna_no():
    assert intersection((0, 1), (0, 2)) == "NO"


def test_r1_comprimento_2_logo_apos_comprimento_1_retorna_yes():
    assert intersection((0, 2), (0, 2)) == "YES"
