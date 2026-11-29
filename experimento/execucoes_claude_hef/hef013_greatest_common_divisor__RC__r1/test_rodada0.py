"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para essas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import greatest_common_divisor


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_primos_entre_si():
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_mdc_cinco():
    assert greatest_common_divisor(25, 15) == 5


# ---------------------------------------------------------------------------
# R1 — Caminho do laço `while b:`
# Laço não executa quando b == 0 -> retorna a diretamente.
# Laço executa ao menos uma vez quando b != 0.
# ---------------------------------------------------------------------------

def test_r1_laco_nao_executa_quando_b_zero_retorna_a():
    # Caminho: while b (falso na primeira avaliação)
    assert greatest_common_divisor(7, 0) == 7


def test_r1_laco_nao_executa_quando_b_zero_a_zero():
    # Caso limite: ambos zero, laço não executa, retorna a == 0
    assert greatest_common_divisor(0, 0) == 0


def test_r1_laco_executa_uma_vez_b_igual_a_um():
    # Caminho: laço executa, resto dá 0 na próxima iteração
    assert greatest_common_divisor(10, 1) == 1


def test_r1_laco_executa_multiplas_vezes():
    # Caminho: várias iterações do algoritmo de Euclides
    assert greatest_common_divisor(1071, 462) == 21


def test_r1_laco_termina_quando_resto_zero_mesmo_com_b_maior():
    # Caso b > a: primeira iteração inverte a e b
    assert greatest_common_divisor(15, 25) == 5


# ---------------------------------------------------------------------------
# R1 — Valores-limite de a e b
# ---------------------------------------------------------------------------

def test_r1_a_zero_b_positivo_retorna_b():
    # a == 0: primeira iteração gera (b, 0 % b) = (b, 0), retorna b
    assert greatest_common_divisor(0, 9) == 9


def test_r1_a_zero_b_um():
    assert greatest_common_divisor(0, 1) == 1


def test_r1_a_igual_b_retorna_o_proprio_valor():
    assert greatest_common_divisor(12, 12) == 12


def test_r1_a_igual_b_igual_a_um():
    assert greatest_common_divisor(1, 1) == 1


def test_r1_a_multiplo_de_b_retorna_b():
    # Resto zero na primeira iteração
    assert greatest_common_divisor(36, 12) == 12


def test_r1_b_multiplo_de_a_retorna_a():
    assert greatest_common_divisor(4, 16) == 4


def test_r1_a_um_b_grande():
    assert greatest_common_divisor(1, 999999) == 1


def test_r1_potencias_de_dois():
    assert greatest_common_divisor(1024, 256) == 256


def test_r1_coprimos_grandes():
    assert greatest_common_divisor(35, 64) == 1


# ---------------------------------------------------------------------------
# R1 — Sinais (comportamento atual com negativos, fixado como está)
# O código usa `%` do Python; o resultado segue o sinal do divisor (b).
# ---------------------------------------------------------------------------

def test_r1_a_negativo_b_positivo():
    # -12 % 18 == 6 -> (18, 6) -> 18 % 6 == 0 -> retorna 6
    assert greatest_common_divisor(-12, 18) == 6


def test_r1_a_positivo_b_negativo():
    # 12 % -18 == -6 -> (-18, -6) -> -18 % -6 == 0 -> retorna -6
    assert greatest_common_divisor(12, -18) == -6


def test_r1_ambos_negativos():
    # -12 % -18 == -12 -> (-18, -12) -> -18 % -12 == -6 -> (-12, -6) -> retorna -6
    assert greatest_common_divisor(-12, -18) == -6


def test_r1_a_negativo_b_zero():
    assert greatest_common_divisor(-7, 0) == -7


def test_r1_a_zero_b_negativo():
    # 0 % -5 == 0 -> (-5, 0) -> retorna -5
    assert greatest_common_divisor(0, -5) == -5


# ---------------------------------------------------------------------------
# R1 — Entradas de tipo inválido
# O código não valida tipos; comportamento atual é levantar TypeError
# ao operar com tipos incompatíveis.
# ---------------------------------------------------------------------------

def test_r1_entrada_float_inteiro_mantem_tipo_float():
    # 12.0 % 8.0 é válido em Python; resultado é float
    resultado = greatest_common_divisor(12.0, 8.0)
    assert resultado == 4.0
    assert isinstance(resultado, float)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 5)




def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)


def test_r1_divisao_por_zero_nao_ocorre_com_b_zero():
    # b == 0 nunca chega a `a % b`, portanto não há ZeroDivisionError
    assert greatest_common_divisor(5, 0) == 5
