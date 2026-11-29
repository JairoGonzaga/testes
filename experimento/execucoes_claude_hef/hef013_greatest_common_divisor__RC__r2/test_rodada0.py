"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual (correto e em produção) do algoritmo de Euclides.
"""
import pytest

from alvo import greatest_common_divisor


# R1 — Exemplos da docstring ---------------------------------------------------

def test_r1_exemplo_docstring_primos_entre_si():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_25_e_15():
    assert greatest_common_divisor(25, 15) == 5


def test_r1_retorna_int():
    assert isinstance(greatest_common_divisor(25, 15), int)


# R1 — Caminho do laço `while b:` ----------------------------------------------

def test_r1_b_zero_nao_entra_no_laco_retorna_a():
    # while b: falso logo na primeira verificação
    assert greatest_common_divisor(7, 0) == 7


def test_r1_a_zero_b_positivo_entra_no_laco_uma_vez():
    # a=0, b=9 -> a,b = 9, 0 % 9 = 0 -> retorna 9
    assert greatest_common_divisor(0, 9) == 9


def test_r1_ambos_zero_retorna_zero():
    # while b falso; retorna a == 0
    assert greatest_common_divisor(0, 0) == 0


def test_r1_b_um_laco_uma_iteracao():
    # a,b = 1, a % 1 = 0 -> retorna 1
    assert greatest_common_divisor(10, 1) == 1


def test_r1_a_menor_que_b_efeito_de_troca():
    # primeira iteração troca a e b
    assert greatest_common_divisor(15, 25) == 5


def test_r1_a_multiplo_de_b():
    # a % b == 0 na primeira iteração
    assert greatest_common_divisor(30, 6) == 6


def test_r1_b_divide_a_exato_primeira_iteracao_zera_b():
    assert greatest_common_divisor(100, 25) == 25


def test_r1_iguais_retorna_o_proprio_valor():
    assert greatest_common_divisor(42, 42) == 42


def test_r1_iguais_um():
    assert greatest_common_divisor(1, 1) == 1


def test_r1_varias_iteracoes_fibonacci():
    # 987 e 610 são consecutivos de Fibonacci -> MDC 1, muitas iterações
    assert greatest_common_divisor(987, 610) == 1


def test_r1_varias_iteracoes_com_fator_comum():
    assert greatest_common_divisor(462, 1071) == 21


# R1 — Valores-limite e grandes ------------------------------------------------

def test_r1_limite_a_um_b_grande():
    assert greatest_common_divisor(1, 10**12) == 1


def test_r1_limite_a_grande_b_um():
    assert greatest_common_divisor(10**12, 1) == 1


def test_r1_inteiros_grandes_com_fator_comum():
    a = 2**40 * 3**5
    b = 2**20 * 3**7
    assert greatest_common_divisor(a, b) == 2**20 * 3**5


def test_r1_potencias_de_dois():
    assert greatest_common_divisor(2**30, 2**20) == 2**20


# R1 — Negativos (comportamento atual do código, sem tratamento explícito) -----

def test_r1_a_negativo_b_positivo():
    # -12 % 8 = 4 em Python -> (8, 4) -> (4, 0) -> 4
    assert greatest_common_divisor(-12, 8) == 4


def test_r1_a_positivo_b_negativo():
    # 12 % -8 = -4 em Python -> (-8, -4) -> (-4, 0) -> -4
    assert greatest_common_divisor(12, -8) == -4


def test_r1_ambos_negativos():
    # -12 % -8 = -4 -> (-8, -4) -> (-4, 0) -> -4
    assert greatest_common_divisor(-12, -8) == -4


def test_r1_a_negativo_b_zero():
    assert greatest_common_divisor(-7, 0) == -7


def test_r1_a_zero_b_negativo():
    # while b: verdadeiro (b != 0); 0 % -5 = 0 -> (-5, 0) -> -5
    assert greatest_common_divisor(0, -5) == -5


# R1 — Entradas inválidas (não tratadas explicitamente no código) --------------

@pytest.mark.parametrize("a, b", [(3.0, 5), (3, 5.0), (3.5, 2.5)])
def test_r1_float_nao_tratado_gera_resultado_float(a, b):
    # O código não valida tipos; com float o laço segue com aritmética float.
    resultado = greatest_common_divisor(a, b)
    assert isinstance(resultado, float)


def test_r1_float_exemplo_resultado_atual():
    assert greatest_common_divisor(3.0, 5) == 1.0


@pytest.mark.parametrize("a, b", [("12", 8), (12, "8")])
def test_r1_string_levanta_typeerror(a, b):
    # Operador % não suportado entre str e int
    with pytest.raises(TypeError):
        greatest_common_divisor(a, b)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 5)


def test_r1_none_em_b_levanta_typeerror():
    # while None: falso -> retorna a; sem erro. Fixa o comportamento atual.
    assert greatest_common_divisor(5, None) == 5
