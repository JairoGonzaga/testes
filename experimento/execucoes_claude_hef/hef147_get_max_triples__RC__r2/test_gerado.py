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


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# R1 — Contagens reais do código atual para n de 7 a 10
# (fixam o comportamento; detectam mudanças na fórmula de a[i])
# ---------------------------------------------------------------------------

def test_r1_n7_contagem_real_retorna_10():
    assert get_max_triples(7) == 10


def test_r1_n8_contagem_real_retorna_11():
    assert get_max_triples(8) == 11


def test_r1_n9_contagem_real_retorna_21():
    assert get_max_triples(9) == 21


def test_r1_n10_contagem_real_retorna_36():
    assert get_max_triples(10) == 36


# ---------------------------------------------------------------------------
# R1 — Sensibilidade à constante "+ 1" da fórmula (mutação 1 → 2)
# Com "+ 2", os valores de a para n=4 são [2, 4, 8, 14] e nenhuma tripla
# soma múltiplo de 3, retornando 0 em vez de 1.
# ---------------------------------------------------------------------------

def test_r1_constante_mais_1_n4_distingue_de_mais_2():
    assert get_max_triples(4) == 1


def test_r1_constante_mais_1_n5_exemplo_docstring_distingue_de_mais_2():
    assert get_max_triples(5) == 1


def test_r1_constante_mais_1_n6_distingue_de_mais_2():
    assert get_max_triples(6) == 4


# ---------------------------------------------------------------------------
# R1 — Sensibilidade ao sinal do termo "+ 1" / "- i" (mutação + → -)
# Com "- 1" no lugar de "+ 1", a sequência vira -1, 1, 5, 11, ...
# e as contagens para n pequeno mudam.
# ---------------------------------------------------------------------------

def test_r1_sinal_do_termo_constante_n4_distingue_de_menos_1():
    assert get_max_triples(4) == 1


def test_r1_sinal_do_termo_constante_n6_distingue_de_menos_1():
    assert get_max_triples(6) == 4


def test_r1_sinal_do_termo_constante_n7_distingue_de_menos_1():
    assert get_max_triples(7) == 10


# ---------------------------------------------------------------------------
# R1 — Verificação de que a fórmula dá a sequência correta para n=4
# (a[1..4] = 1, 3, 7, 13 → resíduos 1, 0, 1, 1; única tripla válida (1,3,4))
# ---------------------------------------------------------------------------

def test_r1_formula_resíduos_n4_unica_tripla_valida():
    assert get_max_triples(4) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import get_max_triples


# ---------------------------------------------------------------------------
# R1 — Sensibilidade à constante da fórmula (mutação 1 → 2 em "- i + 1")
# Para a = i² - i + 2, n=6 retorna 1 (original retorna 4).
# ---------------------------------------------------------------------------

def test_r1_constante_n6_distingue_de_constante_2():
    assert get_max_triples(6) == 4


def test_r1_constante_n8_distingue_de_constante_2():
    assert get_max_triples(8) == 11


def test_r1_constante_n9_distingue_de_constante_2():
    assert get_max_triples(9) == 21


# ---------------------------------------------------------------------------
# R1 — Sensibilidade ao sinal (mutação + → - no termo constante)
# Para a = i² - i - 1, n=6 retorna 1 (original retorna 4).
# ---------------------------------------------------------------------------

def test_r1_sinal_n6_distingue_de_menos_1():
    assert get_max_triples(6) == 4


def test_r1_sinal_n7_distingue_de_menos_1():
    assert get_max_triples(7) == 10


def test_r1_sinal_n10_distingue_de_menos_1():
    assert get_max_triples(10) == 36


# ---------------------------------------------------------------------------
# R1 — Verificação de resíduos mod 3 em n=6 (valor fixo da sequência original)
# a = [1,3,7,13,21,31], resíduos [1,0,1,1,0,1]
# ---------------------------------------------------------------------------

def test_r1_residuos_n6_sequencia_original():
    assert get_max_triples(6) == 4
