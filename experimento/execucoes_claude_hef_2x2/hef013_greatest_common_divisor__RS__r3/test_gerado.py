"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere essas saídas deve fazer o teste falhar.
"""
import pytest

from alvo import greatest_common_divisor


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_primos_coprimos():
    # >>> greatest_common_divisor(3, 5) -> 1
    assert greatest_common_divisor(3, 5) == 1


def test_r1_docstring_exemplo_divisivel():
    # >>> greatest_common_divisor(25, 15) -> 5
    assert greatest_common_divisor(25, 15) == 5


# ---------------------------------------------------------------------------
# R1 — Caminho do laço `while b:` (laço não executado: b == 0)
# ---------------------------------------------------------------------------

def test_r1_b_zero_retorna_a():
    # Laço não entra; retorna a diretamente.
    assert greatest_common_divisor(7, 0) == 7


def test_r1_b_zero_com_a_zero():
    # Ambos zero: laço não entra; retorna a == 0.
    assert greatest_common_divisor(0, 0) == 0


def test_r1_b_zero_com_a_negativo():
    # Laço não entra; retorna a sem alteração, mesmo negativo.
    assert greatest_common_divisor(-12, 0) == -12


def test_r1_b_zero_com_a_um():
    assert greatest_common_divisor(1, 0) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho com a == 0 (laço executa uma vez: a, b = b, 0 % b)
# ---------------------------------------------------------------------------

def test_r1_a_zero_retorna_b():
    # a=0, b=5 -> (5, 0%5=0) -> retorna 5.
    assert greatest_common_divisor(0, 5) == 5


def test_r1_a_zero_com_b_negativo():
    # a=0, b=-9 -> (-9, 0%-9=0) -> retorna -9.
    assert greatest_common_divisor(0, -9) == -9


# ---------------------------------------------------------------------------
# R1 — Laço executa múltiplas iterações (algoritmo de Euclides)
# ---------------------------------------------------------------------------

def test_r1_euclides_multiplas_iteracoes():
    # 48, 18 -> 18, 12 -> 12, 6 -> 6, 0 -> 6
    assert greatest_common_divisor(48, 18) == 6


def test_r1_euclides_fibonacci_consecutivos():
    # Pares de Fibonacci consecutivos são coprimos (caso de maior número de passos).
    assert greatest_common_divisor(89, 55) == 1


def test_r1_euclides_um_divide_outro():
    # a % b == 0 na primeira iteração.
    assert greatest_common_divisor(100, 10) == 10


def test_r1_a_menor_que_b_inverte_na_primeira_iteracao():
    # a < b: primeira iteração troca a e b.
    assert greatest_common_divisor(15, 25) == 5


def test_r1_a_igual_b():
    # a == b: a % b == 0 -> retorna a.
    assert greatest_common_divisor(42, 42) == 42


def test_r1_a_igual_b_um():
    assert greatest_common_divisor(1, 1) == 1


def test_r1_coprimos_grandes():
    assert greatest_common_divisor(1071, 462) == 21


# ---------------------------------------------------------------------------
# R1 — Sinais: comportamento com negativos (sinal segue o operador % do Python)
# ---------------------------------------------------------------------------

def test_r1_a_negativo_b_positivo():
    # -12 % 18 = 6 -> (18, 6) -> (6, 0) -> 6
    assert greatest_common_divisor(-12, 18) == 6


def test_r1_a_positivo_b_negativo():
    # 12 % -18 = -6 -> (-18, -6) -> (-6, 0) -> -6
    assert greatest_common_divisor(12, -18) == -6


def test_r1_ambos_negativos():
    # -12 % -18 = -12 -> (-18, -12) -> (-12, -6) -> (-6, 0) -> -6
    assert greatest_common_divisor(-12, -18) == -6


def test_r1_ambos_negativos_iguais():
    assert greatest_common_divisor(-7, -7) == -7


# ---------------------------------------------------------------------------
# R1 — Valores-limite e grandes inteiros
# ---------------------------------------------------------------------------

def test_r1_limite_um_e_zero_inverso():
    assert greatest_common_divisor(0, 1) == 1


def test_r1_inteiros_grandes():
    assert greatest_common_divisor(10**18, 10**12) == 10**12


def test_r1_inteiros_grandes_coprimos():
    assert greatest_common_divisor(2**61 - 1, 2**31 - 1) == 1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: sem validação de tipo)
# ---------------------------------------------------------------------------

def test_r1_entrada_float_inteira_retorna_float():
    # Sem validação: 12.0 % 8 = 4.0 -> (8, 4.0) -> (4.0, 0.0) -> 4.0
    resultado = greatest_common_divisor(12.0, 8)
    assert resultado == 4
    assert isinstance(resultado, float)


def test_r1_entrada_float_fracionaria_retorna_nao_inteiro():
    # 7.5 % 2.5 = 0.0 -> (2.5, 0.0) -> retorna 2.5
    assert greatest_common_divisor(7.5, 2.5) == 2.5


def test_r1_entrada_bool_tratada_como_inteiro():
    # True == 1, False == 0
    assert greatest_common_divisor(True, 0) == 1
    assert greatest_common_divisor(False, 5) == 5


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 5)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)


def test_r1_b_zero_a_string_retorna_string():
    # Laço não entra por b == 0; retorna a sem validação.
    assert greatest_common_divisor("abc", 0) == "abc"


def test_r1_divisao_por_zero_nao_ocorre_com_b_zero():
    # Garante que b == 0 nunca executa a % b.
    assert greatest_common_divisor(0, 0) == 0
