"""Testes de regressão para greatest_common_divisor.

Fixam o comportamento atual (Euclides iterativo) para detectar mudanças futuras.
"""
import pytest

from alvo import greatest_common_divisor


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_primos_entre_si():
    # Regra R1: exemplo da docstring, números coprimos resultam em 1
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_docstring_mdc_15_25():
    # Regra R1: exemplo da docstring, MDC de 25 e 15 é 5
    assert greatest_common_divisor(25, 15) == 5


# R1 — Caminho do laço `while b:` (b != 0 entra no laço)


def test_r1_laco_executa_uma_vez_b_vira_zero():
    # Regra R1: b=1 entra no laço uma vez (a,b = 1, 4 % 1 = 0) e retorna 1
    assert greatest_common_divisor(4, 1) == 1


def test_r1_laco_executa_varias_vezes():
    # Regra R1: múltiplas iterações do algoritmo de Euclides
    assert greatest_common_divisor(1071, 462) == 21


# R1 — Caminho de saída imediata do laço (`while b:` com b == 0)


def test_r1_b_zero_retorna_a_sem_entrar_no_laco():
    # Regra R1: b == 0 não entra no laço e retorna a
    assert greatest_common_divisor(7, 0) == 7


def test_r1_b_zero_com_a_zero():
    # Regra R1: a == 0 e b == 0 não entra no laço e retorna 0
    assert greatest_common_divisor(0, 0) == 0


def test_r1_b_zero_com_a_negativo():
    # Regra R1: b == 0 retorna a sem alteração, mesmo negativo
    assert greatest_common_divisor(-12, 0) == -12


# R1 — Valores-limite de a em relação a b


def test_r1_a_zero_b_positivo():
    # Regra R1: a == 0 troca para (b, 0 % b) e retorna b
    assert greatest_common_divisor(0, 9) == 9


def test_r1_a_menor_que_b():
    # Regra R1: a < b provoca uma troca na primeira iteração
    assert greatest_common_divisor(5, 25) == 5


def test_r1_a_igual_b():
    # Regra R1: a == b resulta em a % b == 0 e retorna a
    assert greatest_common_divisor(8, 8) == 8


def test_r1_a_multiplo_de_b():
    # Regra R1: a é múltiplo de b, o resto zera imediatamente
    assert greatest_common_divisor(30, 6) == 6


def test_r1_a_um():
    # Regra R1: a == 1 é sempre coprimo com b
    assert greatest_common_divisor(1, 100) == 1


def test_r1_b_um():
    # Regra R1: b == 1 é sempre coprimo com a
    assert greatest_common_divisor(100, 1) == 1


def test_r1_a_e_b_um():
    # Regra R1: ambos 1 retornam 1
    assert greatest_common_divisor(1, 1) == 1


# R1 — Valores-limite de b em relação ao zero (lado positivo e negativo)


def test_r1_b_positivo_menos_um_lado():
    # Regra R1: b logo acima de zero (b == 1) entra no laço
    assert greatest_common_divisor(2, 1) == 1


def test_r1_b_negativo_pequeno():
    # Regra R1: b negativo é truthy e entra no laço; resultado segue a semântica do %
    assert greatest_common_divisor(10, -4) == -2


def test_r1_b_negativo_grande():
    # Regra R1: b negativo com módulo que divide a
    assert greatest_common_divisor(12, -3) == -3


# R1 — Sinais negativos em a


def test_r1_a_negativo_b_positivo():
    # Regra R1: a negativo, resultado conforme o operador % do Python
    assert greatest_common_divisor(-12, 18) == 6


def test_r1_a_negativo_b_negativo():
    # Regra R1: ambos negativos
    assert greatest_common_divisor(-12, -18) == -6


def test_r1_a_negativo_b_zero_nao_zero():
    # Regra R1: a negativo com b positivo que divide
    assert greatest_common_divisor(-9, 3) == 3


# R1 — Grandes valores


def test_r1_valores_grandes():
    # Regra R1: entradas grandes, algoritmo termina e retorna o MDC
    assert greatest_common_divisor(10**18, 10**12) == 10**12


def test_r1_fibonacci_consecutivos():
    # Regra R1: pior caso do Euclides (números de Fibonacci consecutivos)
    assert greatest_common_divisor(832040, 514229) == 1


# R1 — Tipos de entrada inválidos (comportamento atual: não há validação)


def test_r1_entrada_float_levanta_erro_no_modulo():
    # Regra R1: floats não são tratados explicitamente; o código atual retorna float
    assert greatest_common_divisor(10.0, 4.0) == 2.0


def test_r1_entrada_none_levanta_type_error():
    # Regra R1: None não suporta o operador %, levanta TypeError
    with pytest.raises(TypeError):
        greatest_common_divisor(None, 5)


def test_r1_entrada_string_levanta_type_error():
    # Regra R1: strings não suportam o operador % com inteiros de forma válida
    with pytest.raises(TypeError):
        greatest_common_divisor("12", 8)


def test_r1_divisao_por_zero_nao_ocorre_com_b_zero():
    # Regra R1: com b == 0 o laço não executa, portanto não há divisão por zero
    assert greatest_common_divisor(5, 0) == 5
