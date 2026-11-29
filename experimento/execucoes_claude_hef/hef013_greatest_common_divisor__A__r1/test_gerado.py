import pytest

from alvo import greatest_common_divisor


# R1 — Retorna o máximo divisor comum de dois inteiros a e b.
# Exemplos da docstring: (3, 5) -> 1 e (25, 15) -> 5.

def test_r1_exemplo_primos_entre_si_retorna_1():
    # Exemplo da docstring: 3 e 5 são primos entre si, MDC = 1
    assert greatest_common_divisor(3, 5) == 1


def test_r1_exemplo_com_divisor_comum_retorna_5():
    # Exemplo da docstring: MDC(25, 15) = 5
    assert greatest_common_divisor(25, 15) == 5


def test_r1_ordem_dos_argumentos_nao_altera_resultado():
    # MDC é simétrico: MDC(a, b) == MDC(b, a)
    assert greatest_common_divisor(15, 25) == greatest_common_divisor(25, 15)
    assert greatest_common_divisor(5, 3) == greatest_common_divisor(3, 5)


def test_r1_um_argumento_divide_o_outro():
    # Se a divide b, o MDC é a
    assert greatest_common_divisor(4, 12) == 4
    assert greatest_common_divisor(12, 4) == 4


def test_r1_mesmo_valor_nos_dois_argumentos():
    # MDC(n, n) = n
    assert greatest_common_divisor(7, 7) == 7
    assert greatest_common_divisor(100, 100) == 100


def test_r1_valor_com_1_retorna_1():
    # 1 é divisor de qualquer inteiro, logo MDC(n, 1) = 1
    assert greatest_common_divisor(1, 1) == 1
    assert greatest_common_divisor(1, 97) == 1
    assert greatest_common_divisor(97, 1) == 1


def test_r1_resultado_divide_ambos_os_argumentos():
    # Propriedade do MDC: o resultado divide a e b
    a, b = 84, 36
    resultado = greatest_common_divisor(a, b)
    assert a % resultado == 0
    assert b % resultado == 0


def test_r1_resultado_e_o_maior_divisor_comum():
    # MDC(84, 36) = 12; nenhum divisor comum maior que 12 deve existir
    resultado = greatest_common_divisor(84, 36)
    assert resultado == 12
    divisores_comuns = [d for d in range(1, 85) if 84 % d == 0 and 36 % d == 0]
    assert max(divisores_comuns) == resultado
