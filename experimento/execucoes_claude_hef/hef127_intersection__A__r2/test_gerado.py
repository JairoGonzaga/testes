import pytest
from alvo import intersection


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (input/output samples)
# ---------------------------------------------------------------------------

def test_r1_exemplo_intervalos_adjacentes_sem_area_comum():
    # Intersecção (2, 2): comprimento 0, não é primo -> "NO"
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_exemplo_intersecao_contem_zero_nao_primo():
    # Intersecção (0, 1): comprimento 1, não é primo -> "NO"
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_exemplo_comprimento_primo_com_negativos():
    # Intersecção (-3, -1): comprimento 2, que é primo -> "YES"
    assert intersection((-3, -1), (-5, 5)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring: intersecção (2, 3) de (1, 3) e (2, 4)
# comprimento 1, não primo -> "NO"
# ---------------------------------------------------------------------------

def test_r1_exemplo_intersecao_comprimento_um_nao_primo():
    assert intersection((1, 3), (2, 4)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Comprimento da intersecção é primo -> "YES"
# ---------------------------------------------------------------------------

def test_r1_comprimento_dois_primo_retorna_yes():
    # Intersecção (0, 2): comprimento 2 (primo)
    assert intersection((0, 3), (0, 2)) == "YES"


def test_r1_comprimento_tres_primo_retorna_yes():
    # Intersecção (1, 4): comprimento 3 (primo)
    assert intersection((1, 4), (0, 10)) == "YES"


def test_r1_comprimento_cinco_primo_retorna_yes():
    assert intersection((0, 5), (0, 5)) == "YES"


def test_r1_comprimento_sete_primo_retorna_yes():
    assert intersection((-10, -3), (-10, 0)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Comprimento da intersecção não é primo -> "NO"
# ---------------------------------------------------------------------------

def test_r1_comprimento_quatro_nao_primo_retorna_no():
    assert intersection((0, 4), (0, 4)) == "NO"


def test_r1_comprimento_seis_nao_primo_retorna_no():
    assert intersection((0, 6), (0, 10)) == "NO"


def test_r1_comprimento_nove_nao_primo_retorna_no():
    assert intersection((0, 9), (0, 9)) == "NO"


def test_r1_comprimento_zero_nao_primo_retorna_no():
    # Intervalos que se tocam em um único ponto: intersecção de comprimento 0
    assert intersection((0, 2), (2, 5)) == "NO"


def test_r1_comprimento_um_nao_primo_retorna_no():
    assert intersection((0, 1), (0, 5)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Intervalos que não se intersectam -> "NO"
# ---------------------------------------------------------------------------

def test_r1_intervalos_disjuntos_retorna_no():
    assert intersection((1, 2), (5, 8)) == "NO"


def test_r1_intervalo_a_esquerda_disjunto_retorna_no():
    assert intersection((-10, -5), (0, 3)) == "NO"


def test_r1_intervalos_disjuntos_negativos_retorna_no():
    assert intersection((-8, -6), (-3, -1)) == "NO"


def test_r1_intervalos_disjuntos_mesmo_tamanho_primo_retorna_no():
    # Os dois intervalos têm comprimento 3 (primo), mas não se intersectam
    assert intersection((0, 3), (10, 13)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Valores-limite de fronteira (intervalos fechados)
# ---------------------------------------------------------------------------

def test_r1_fronteira_toque_em_um_ponto_retorna_no():
    # Intervalos fechados se tocam em 2: intersecção (2, 2), comprimento 0
    assert intersection((0, 2), (2, 4)) == "NO"


def test_r1_fronteira_toque_em_um_ponto_negativo_retorna_no():
    assert intersection((-5, -3), (-3, -1)) == "NO"


def test_r1_fronteira_intervalos_identicos_de_um_ponto_retorna_no():
    assert intersection((4, 4), (4, 4)) == "NO"


def test_r1_fronteira_intervalo_de_um_ponto_dentro_de_outro_retorna_no():
    # Intersecção (3, 3), comprimento 0
    assert intersection((3, 3), (0, 10)) == "NO"


def test_r1_fronteira_inclusao_de_extremos_comprimento_primo():
    # Intervalos fechados: (0, 3) ∩ (0, 5) = (0, 3), comprimento 3 (primo)
    assert intersection((0, 3), (0, 5)) == "YES"


def test_r1_fronteira_intervalo_contido_comprimento_primo():
    # (1, 4) contido em (0, 10): intersecção (1, 4), comprimento 3
    assert intersection((1, 4), (0, 10)) == "YES"


# ---------------------------------------------------------------------------
# R1 — Ordem dos intervalos não altera o resultado
# ---------------------------------------------------------------------------

def test_r1_ordem_dos_argumentos_nao_altera_resultado_yes():
    assert intersection((0, 3), (0, 5)) == intersection((0, 5), (0, 3)) == "YES"


def test_r1_ordem_dos_argumentos_nao_altera_resultado_no():
    assert intersection((1, 2), (2, 3)) == intersection((2, 3), (1, 2)) == "NO"


# ---------------------------------------------------------------------------
# R1 — Intervalos com início igual a fim (um ponto) e intersecção não vazia
# ---------------------------------------------------------------------------

def test_r1_ponto_dentro_de_intervalo_retorna_no():
    assert intersection((5, 5), (3, 7)) == "NO"


def test_r1_intersecao_de_comprimento_dois_com_negativos_yes():
    # (-4, -1) ∩ (-6, -2) = (-4, -2), comprimento 2 (primo)
    assert intersection((-4, -1), (-6, -2)) == "YES"
