"""Testes gerados pela condição B2 (agente v2) para hef036_fizz_buzz."""

import math

import pytest

from alvo import fizz_buzz


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: n=50 não contém números com dígito 7 divisíveis por 11 ou 13 abaixo de 50 (77 não é < 50; 13*? sem 7 até 49)
    assert fizz_buzz(50) == 0


def test_c2_r1():
    # [R1/normal] Exemplo da docstring: n=78 conta 7 em 77 (divisível por 11), resultado 2 (dois dígitos 7)
    assert fizz_buzz(78) == 2


def test_c3_r1():
    # [R1/normal] Exemplo da docstring: n=79 inclui 77 (dois 7s) e 78 não tem 7; 70 não é divisível por 11 ou 13; total 3 contando 7 em 77 (2) e 70 (1)
    assert fizz_buzz(79) == 3


def test_c4_r1():
    # [R1/fronteira] n=0: nenhum inteiro menor que 0 positivo considerado; resultado 0
    assert fizz_buzz(0) == 0


def test_c5_r1():
    # [R1/fronteira] n=1: somente inteiros menores que 1 (zero e negativos) devem ser considerados; sem dígito 7
    assert fizz_buzz(1) == 0


def test_c6_r1():
    # [R1/fronteira] n=7: inteiros menores que 7 não contêm dígito 7
    assert fizz_buzz(7) == 0


def test_c7_r1():
    # [R1/fronteira] n=8: o inteiro 7 não é divisível por 11 nem 13, então não conta
    assert fizz_buzz(8) == 0


def test_c8_r1():
    # [R1/fronteira] n=77 (exclusivo): 77 não é contado, pois só inteiros menores que n são considerados; restam 70 a 76 sem divisores 11/13 com dígito 7 exceto nada
    assert fizz_buzz(77) == 0


def test_c9_r1():
    # [R1/fronteira] n=78 (exclusivo de 78 o 77 entra): 77 conta dois dígitos 7 — já coberto em C2; aqui n=77 inclui 70 mas não 77, verificando limite exclusivo
    assert fizz_buzz(78) == 2


def test_c10_r1():
    # [R1/normal] Número 7 isolado não é divisível por 11 ou 13; n=8 já testado, verifica que 7 não conta mesmo em n maior: n=20 (inteiros divisíveis por 11 ou 13 abaixo de 20: 11, 13; sem dígito 7)
    assert fizz_buzz(20) == 0


def test_c11_r1():
    # [R1/normal] Divisíveis por 13 com dígito 7: 13*... o inteiro 65 (=5*13) não tem 7; n=40: divisíveis por 11 ou 13 abaixo de 40 são 11,13,22,26,33,39; nenhum tem 7, resultado 0
    assert fizz_buzz(40) == 0


def test_c12_r1():
    # [R1/normal] Divisível por 13 com dígito 7: 70 não é divisível por 13; 91 = 7*13 contém 7 (1 ocorrência). n=92 deve dar 1 (91 conta, 77 conta 2 — total 3 para n=92)
    assert fizz_buzz(92) == 3


def test_c13_r1():
    # [R1/normal] n=100: somam-se 7s em 77 (2), 70 não divisível por 11/13, 87 não divisível, 91 (1 ocorrência), 97 não divisível; total esperado 3 até 99 com 77 (2) e 91 (1)
    assert fizz_buzz(100) == 3


def test_c14_r1():
    # [R1/normal] n=50 com contexto: entre 0 e 49, divisíveis por 11 ou 13 com 7? Nenhum (11,13,22,26,33,39,44,48); resultado 0
    assert fizz_buzz(60) == 0


def test_c15_r1():
    # [R1/normal] n=170: 77 (2), 91 (1), 117 (1, divisível por 13), 130 não tem 7, 143 (=11*13) não tem 7 com dígito 7 em 1-4-3? contém 4-3 sem 7; 147 (=3*49 não divisível), 154 (=11*14) sem 7? 154 tem 5,4 — sem; 165 s
    assert fizz_buzz(170) == 4


def test_c16_r1():
    # [R1/normal] n=1000 com acumulação de ocorrências de 7 em múltiplos de 11 ou 13 abaixo de 1000
    assert fizz_buzz(1000) == 36


def test_c17_r1():
    # [R1/normal] Número 77 conta dois 7s quando n=78 (mesmo caso que C2), reforçando contagem múltipla no mesmo inteiro via n=78
    assert fizz_buzz(78) == 2


def test_c18_r1():
    # [R1/fronteira] n negativo: nenhum inteiro menor que n positivo; resultado 0
    assert fizz_buzz(-5) == 0


def test_c19_r1():
    # [R1/invalida] Entrada não inteira (float): assinatura exige int, espera-se TypeError
    with pytest.raises(TypeError):
        fizz_buzz(50.5)


def test_c20_r1():
    # [R1/invalida] Entrada não numérica (string): espera-se TypeError
    with pytest.raises(TypeError):
        fizz_buzz('50')
