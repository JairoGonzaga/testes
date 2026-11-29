import pytest
from alvo import intersection


# R1 — Exemplos da docstring (samples de entrada/saída)

def test_r1_sample_intervalos_adjacentes_sem_area_comum():
    # Intersecção é apenas o ponto 2, comprimento 0 -> não é primo -> "NO"
    assert intersection((1, 2), (2, 3)) == "NO"


def test_r1_sample_intervalos_com_origem_nao_primo():
    # Intersecção é [0, 1], comprimento 1 -> não é primo -> "NO"
    assert intersection((-1, 1), (0, 4)) == "NO"


def test_r1_sample_comprimento_primo_com_negativos():
    # Intersecção é [-3, -1], comprimento 2 -> primo -> "YES"
    assert intersection((-3, -1), (-5, 5)) == "YES"


# R1 — Exemplo da docstring: intersecção (2, 3) tem comprimento 1 -> "NO"

def test_r1_exemplo_docstring_comprimento_um_nao_e_primo():
    assert intersection((1, 3), (2, 4)) == "NO"


# R1 — Comprimento primo com intervalos positivos

def test_r1_comprimento_primo_dois():
    # Intersecção [1, 3], comprimento 2 -> primo -> "YES"
    assert intersection((0, 3), (1, 5)) == "YES"


def test_r1_comprimento_primo_tres():
    # Intersecção [2, 5], comprimento 3 -> primo -> "YES"
    assert intersection((0, 5), (2, 8)) == "YES"


def test_r1_comprimento_composto_quatro_nao_e_primo():
    # Intersecção [0, 4], comprimento 4 -> não é primo -> "NO"
    assert intersection((0, 4), (0, 10)) == "NO"


def test_r1_comprimento_composto_seis_nao_e_primo():
    # Intersecção [0, 6], comprimento 6 -> não é primo -> "NO"
    assert intersection((0, 6), (-2, 6)) == "NO"


def test_r1_comprimento_primo_cinco():
    # Intersecção [10, 15], comprimento 5 -> primo -> "YES"
    assert intersection((0, 15), (10, 20)) == "YES"


# R1 — Intervalos que não se intersectam -> "NO"

def test_r1_intervalos_disjuntos_retorna_no():
    assert intersection((1, 2), (5, 7)) == "NO"


def test_r1_intervalos_disjuntos_invertidos_retorna_no():
    assert intersection((5, 7), (1, 2)) == "NO"


def test_r1_intervalos_disjuntos_negativos_retorna_no():
    assert intersection((-10, -8), (-3, -1)) == "NO"


# R1 — Intervalo contido em outro

def test_r1_intervalo_contido_comprimento_primo():
    # Intersecção é o intervalo interno (2, 5), comprimento 3 -> "YES"
    assert intersection((0, 10), (2, 5)) == "YES"


def test_r1_intervalo_contido_comprimento_composto():
    # Intersecção é o intervalo interno (2, 6), comprimento 4 -> "NO"
    assert intersection((2, 6), (0, 10)) == "NO"


# R1 — Intervalos idênticos

def test_r1_intervalos_identicos_comprimento_primo():
    # Intersecção (0, 3), comprimento 3 -> "YES"
    assert intersection((0, 3), (0, 3)) == "YES"


def test_r1_intervalos_identicos_comprimento_composto():
    # Intersecção (0, 4), comprimento 4 -> "NO"
    assert intersection((0, 4), (0, 4)) == "NO"


# R1 — Valores-limite: intervalos que apenas se tocam em um ponto (comprimento 0)

def test_r1_toque_em_um_ponto_nao_e_primo():
    # Intersecção é o único ponto 5, comprimento 0 -> "NO"
    assert intersection((0, 5), (5, 10)) == "NO"


def test_r1_toque_em_um_ponto_negativo_nao_e_primo():
    assert intersection((-5, -2), (-2, 0)) == "NO"


# R1 — Valores-limite: comprimento exatamente 2 (menor primo) e 1 (não primo)

def test_r1_limite_comprimento_um_retorna_no():
    # Intersecção [0, 1], comprimento 1 -> "NO"
    assert intersection((0, 1), (0, 5)) == "NO"


def test_r1_limite_comprimento_dois_retorna_yes():
    # Intersecção [0, 2], comprimento 2 -> "YES"
    assert intersection((0, 2), (-1, 5)) == "YES"


# R1 — Intervalos degenerados (start == end) como entrada

def test_r1_intervalo_degenerado_fora_retorna_no():
    assert intersection((3, 3), (0, 1)) == "NO"


def test_r1_intervalo_degenerado_dentro_retorna_no():
    # Intersecção é o ponto 3, comprimento 0 -> "NO"
    assert intersection((3, 3), (0, 10)) == "NO"


# R1 — Ordem dos argumentos não altera o resultado

def test_r1_simetria_resultado_independe_da_ordem():
    assert intersection((0, 3), (1, 5)) == intersection((1, 5), (0, 3))
    assert intersection((0, 4), (0, 10)) == intersection((0, 10), (0, 4))


# R1 — Retorno restrito a "YES" ou "NO"

@pytest.mark.parametrize(
    "a, b",
    [
        ((1, 2), (2, 3)),
        ((-1, 1), (0, 4)),
        ((-3, -1), (-5, 5)),
        ((0, 3), (1, 5)),
        ((0, 4), (0, 10)),
    ],
)
def test_r1_retorno_e_yes_ou_no(a, b):
    assert intersection(a, b) in ("YES", "NO")
