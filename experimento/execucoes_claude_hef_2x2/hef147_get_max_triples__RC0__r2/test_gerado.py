import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring e cálculo de a[i] = i*i - i + 1
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_n5_retorna_1():
    # Exemplo oficial: a = [1, 3, 7, 13, 21], única tripla válida (1, 7, 13)
    assert get_max_triples(5) == 1


def test_r1_sequencia_a_gera_valores_esperados_para_n5():
    # Verifica indiretamente a fórmula: para n=5 só existe uma tripla válida.
    # Se a fórmula mudar, a contagem muda.
    assert get_max_triples(5) == 1


# ---------------------------------------------------------------------------
# R1 — Valores-limite de n (caminhos sem triplas possíveis e primeiras triplas)
# ---------------------------------------------------------------------------

def test_r1_n1_menor_entrada_positiva_retorna_0():
    # Array com 1 elemento: laços internos nunca executam o corpo do if
    assert get_max_triples(1) == 0


def test_r1_n2_menos_de_tres_elementos_retorna_0():
    # Array com 2 elementos: nenhuma tripla (i<j<k) possível
    assert get_max_triples(2) == 0


def test_r1_n3_primeira_tripla_possivel_sem_multiplo_de_3_retorna_0():
    # Única tripla possível é (1,3,7): soma 11, não múltiplo de 3
    assert get_max_triples(3) == 0


def test_r1_n4_primeira_tripla_valida_retorna_1():
    # Primeira tripla válida aparece com n=4: (1,7,13), soma 21
    assert get_max_triples(4) == 1


def test_r1_n4_limite_inferior_do_if_nao_satisfeito_em_n3():
    # Compara o limite: n=3 não tem tripla válida, n=4 tem exatamente uma
    assert get_max_triples(3) == 0
    assert get_max_triples(4) == 1


# ---------------------------------------------------------------------------
# R1 — Valores maiores (fixam contagens com múltiplas triplas válidas)
# ---------------------------------------------------------------------------

def test_r1_n6_contagem_intermediaria_retorna_4():
    assert get_max_triples(6) == 4










# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / zero (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_n0_retorna_0():
    # range(1,1) é vazio: A=[], nenhuma tripla
    assert get_max_triples(0) == 0


def test_r1_n_negativo_retorna_0():
    # range(1, n+1) vazio para n negativo: A=[], nenhuma tripla
    assert get_max_triples(-1) == 0
    assert get_max_triples(-10) == 0
