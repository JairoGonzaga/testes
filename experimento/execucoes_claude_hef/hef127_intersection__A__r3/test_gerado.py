import pytest
from alvo import intersection


# R1 — Exemplos da docstring (input/output samples)

def test_r1_exemplo_sem_intersecao_de_comprimento_primo():
    # Intersecção (2, 2) -> comprimento 0, não é primo -> "NO"
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_exemplo_intersecao_negativa_nao_primo():
    # Intersecção (0, 1) -> comprimento 1, não é primo -> "NO"
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_exemplo_intersecao_negativa_primo():
    # Intersecção (-3, -1) -> comprimento 2, é primo -> "YES"
    assert intersection((-3, -1), (-5, 5)) == "YES"


# R1 — Exemplo da docstring: (1,3) e (2,4) -> intersecção (2,3), comprimento 1 -> "NO"

def test_r1_exemplo_docstring_comprimento_1_nao_primo():
    assert intersection((1, 3), (2, 4)) == "NO"


# R1 — Se o comprimento da intersecção é primo, retornar "YES"

def test_r1_comprimento_2_primo_retorna_yes():
    # Intersecção (0, 2) -> comprimento 2
    assert intersection((0, 3), (0, 2)) == "YES"


def test_r1_comprimento_3_primo_retorna_yes():
    # Intersecção (0, 3) -> comprimento 3
    assert intersection((0, 5), (0, 3)) == "YES"


def test_r1_comprimento_5_primo_retorna_yes():
    # Intersecção (10, 15) -> comprimento 5
    assert intersection((0, 20), (10, 15)) == "YES"


def test_r1_comprimento_7_primo_retorna_yes():
    # Intersecção (0, 7) -> comprimento 7
    assert intersection((0, 7), (-3, 10)) == "YES"


# R1 — Se o comprimento da intersecção não é primo, retornar "NO"

def test_r1_comprimento_4_nao_primo_retorna_no():
    # Intersecção (0, 4) -> comprimento 4
    assert intersection((0, 4), (-2, 10)) == "NO"


def test_r1_comprimento_6_nao_primo_retorna_no():
    # Intersecção (0, 6) -> comprimento 6
    assert intersection((0, 6), (0, 10)) == "NO"


def test_r1_comprimento_9_nao_primo_retorna_no():
    # Intersecção (0, 9) -> comprimento 9
    assert intersection((0, 9), (0, 9)) == "NO"


# R1 — Comprimento 0 (intervalos que se tocam em um ponto) não é primo -> "NO"

def test_r1_intersecao_de_um_ponto_retorna_no():
    # Intersecção (2, 2) -> comprimento 0
    assert intersection((0, 2), (2, 5)) == "NO"


# R1 — Se os intervalos não se intersectam, retornar "NO"

def test_r1_intervalos_disjuntos_retornam_no():
    assert intersection((1, 2), (5, 8)) == "NO"


def test_r1_intervalos_disjuntos_negativos_retornam_no():
    assert intersection((-10, -8), (-5, -1)) == "NO"


def test_r1_intervalos_disjuntos_ordem_invertida_retornam_no():
    assert intersection((5, 8), (1, 2)) == "NO"


# R1 — Intervalos fechados: os extremos contam (fronteira de contato)

def test_r1_intervalos_se_tocam_no_extremo_retornam_no():
    # Intervalos fechados (1,2) e (2,3) se intersectam em {2}, comprimento 0 -> "NO"
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_extremos_incluidos_comprimento_primo():
    # Intervalos fechados: (0,2) e (0,2) -> intersecção (0,2), comprimento 2 -> "YES"
    assert intersection((0, 2), (0, 2)) == "YES"


def test_r1_intervalo_contido_no_outro():
    # (2,5) contido em (0,10) -> intersecção (2,5), comprimento 3 -> "YES"
    assert intersection((0, 10), (2, 5)) == "YES"
    # Ordem invertida deve dar o mesmo resultado
    assert intersection((2, 5), (0, 10)) == "YES"


# R1 — Intervalos com início igual a fim (pontos degenerados)

def test_r1_ambos_intervalos_degenerados_iguais():
    # (3,3) e (3,3) -> intersecção (3,3), comprimento 0 -> "NO"
    assert intersection((3, 3), (3, 3)) == "NO"


def test_r1_ponto_degenerado_fora_do_outro_intervalo():
    assert intersection((3, 3), (0, 2)) == "NO"


# R1 — Comprimento primo com intervalos negativos

def test_r1_intersecao_negativa_comprimento_3_primo():
    # Intersecção (-6, -3) -> comprimento 3 -> "YES"
    assert intersection((-6, -3), (-10, -3)) == "YES"


def test_r1_intersecao_negativa_comprimento_4_nao_primo():
    # Intersecção (-4, 0) -> comprimento 4 -> "NO"
    assert intersection((-4, 0), (-10, 0)) == "NO"


# R1 — Intersecção que cruza o zero

def test_r1_intersecao_cruzando_zero_comprimento_primo():
    # Intersecção (-1, 4) -> comprimento 5 -> "YES"
    assert intersection((-1, 4), (-5, 10)) == "YES"


def test_r1_intersecao_cruzando_zero_comprimento_nao_primo():
    # Intersecção (-2, 2) -> comprimento 4 -> "NO"
    assert intersection((-2, 2), (-5, 5)) == "NO"


# R1 — Comutatividade: a ordem dos intervalos não altera o resultado

@pytest.mark.parametrize(
    "a, b",
    [
        ((0, 3), (0, 2)),
        ((0, 4), (-2, 10)),
        ((1, 2), (5, 8)),
        ((-3, -1), (-5, 5)),
    ],
)
def test_r1_ordem_dos_intervalos_nao_altera_resultado(a, b):
    assert intersection(a, b) == intersection(b, a)


# R1 — Saída restrita a "YES" ou "NO"

@pytest.mark.parametrize(
    "a, b",
    [
        ((1, 2), (2, 3)),
        ((-1, 1), (0, 4)),
        ((-3, -1), (-5, 5)),
        ((0, 10), (2, 5)),
        ((1, 2), (5, 8)),
    ],
)
def test_r1_retorno_e_yes_ou_no(a, b):
    assert intersection(a, b) in ("YES", "NO")
