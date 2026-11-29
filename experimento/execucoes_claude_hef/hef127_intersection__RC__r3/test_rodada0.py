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


