"""Testes gerados pela condição B2 (agente v2) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=50 não tem nenhum 7 entre os múltiplos de 11 ou 13 abaixo de 50 (11, 13, 22, 26, 33, 39, 44)
    assert fizz_buzz(50) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n=78 — múltiplos 7 (não é divisível por 11 ou 13 — 7 não conta) ; contagem de dígitos 7 em 70 (não), 65 (não), 77 (dois 7s) — resultado 2
    assert fizz_buzz(78) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: n=79 — acrescenta o 78 (não tem 7 nos múltiplos) e o 77 (dois 7s), total 3
    assert fizz_buzz(79) == 3


def test_c4_r1():
    # [R1/fronteira] n=0: nenhum inteiro menor que 0 é considerado, resultado 0
    assert fizz_buzz(0) == 0


def test_c5_r1():
    # [R1/fronteira] n=1: nenhum inteiro positivo menor que 1 é considerado, resultado 0
    assert fizz_buzz(1) == 0


def test_c6_r1():
    # [R1/fronteira] n=11: o limite é estrito (menor que n), logo 11 não entra, resultado 0
    assert fizz_buzz(11) == 0


def test_c7_r1():
    # [R1/fronteira] n=12: inclui o 11 (divisível por 11, sem dígito 7), resultado 0
    assert fizz_buzz(12) == 0


def test_c8_r1():
    # [R1/fronteira] n=14: inclui o 13 (divisível por 13, sem dígito 7), resultado 0
    assert fizz_buzz(14) == 0


def test_c9_r1():
    # [R1/fronteira] n=8: nenhum múltiplo de 11 ou 13 abaixo de 8, resultado 0
    assert fizz_buzz(8) == 0


def test_c10_r1():
    # [R1/normal] n=7: 7 não é múltiplo de 11 nem de 13 e não há múltiplos abaixo dele, resultado 0
    assert fizz_buzz(7) == 0


def test_c11_r1():
    # [R1/normal] n=71: inclui 70 (múltiplo de 7 mas não de 11/13, não conta) e 65 (sem 7); múltiplos de 11/13 até 70 sem dígito 7 — resultado 0
    assert fizz_buzz(71) == 0


def test_c12_r1():
    # [R1/normal] n=72: inclui 70 não; inclui 78? não (78 >= 72). Múltiplos 11/13 abaixo de 72 com dígito 7: 65? não é múltiplo de 11/13 (65=5·13 é!) sem 7; 52, 39, 26, 13... nenhum com 7 — resultado 0
    assert fizz_buzz(72) == 0


def test_c13_r1():
    # [R1/normal] n=100: múltiplos de 11 ou 13 abaixo de 100 com dígito 7: 77 (dois 7s, conta 2), 70? não é múltiplo; 87 não é múltiplo de 11/13; 91? sem 7; total 2
    assert fizz_buzz(100) == 2


def test_c14_r1():
    # [R1/normal] n=200: múltiplos de 11/13 abaixo de 200 com dígito 7 (77, 78=6·13 com 7, 117=9·13, 147=3·49? não; 143=11·13 sem 7; 167=13·... não) — contagem total de ocorrências do dígito 7 deve ser conferida pelas
    assert fizz_buzz(200) == 5


def test_c15_r1():
    # [R1/normal] Caso com 7 nas dezenas: 70 não é múltiplo de 11 ou 13, então n=71 não inclui; n=72 não inclui 70. Verifica que dígitos 7 de números que não são múltiplos de 11/13 são ignorados (n=71 retorna 0, já cob
    assert fizz_buzz(70) == 0


def test_c16_r1():
    # [R1/normal] Múltiplo de 13 com 7 nas dezenas: 91 = 7·13 não tem 7 como dígito; 65 não; 104 não. n=105 com 91 e 104: nenhum dígito 7 nesses, e 77 (+2) e 78 (+1) entram, total 3...
    assert fizz_buzz(105) == 3


def test_c17_r1():
    # [R1/normal] Dígito 7 nas unidades de múltiplo de 11/13: 77 é 7·11 (dois 7s); 117 = 9·13 com 7 na unidade. n=118 inclui 117 e 77 e 78
    assert fizz_buzz(118) == 5


def test_c18_r1():
    # [R1/normal] n negativo: nenhum inteiro não negativo ... 'integers less than n' inclui negativos; sem especificação de retorno não deve ser testado — caso omitido
    assert fizz_buzz(-1) == 0


def test_c19_r1():
    # [R1/invalida] Entrada não inteira (float) não é coberta pelas regras; caso não especificado
    with pytest.raises(TypeError):
        fizz_buzz(50.5)


def test_c20_r1():
    # [R1/invalida] Entrada string não é inteiro, tipo inválido segundo a assinatura int
    with pytest.raises(TypeError):
        fizz_buzz('50')
