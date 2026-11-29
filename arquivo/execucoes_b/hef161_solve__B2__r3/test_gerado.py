"""Testes gerados pela condição B2 (agente v2) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String apenas com dígitos não contém letras, portanto deve ser invertida
    assert solve('1234') == '4321'


def test_c2_r1():
    # [R1/normal] Letras minúsculas devem ser convertidas para maiúsculas
    assert solve('ab') == 'AB'


def test_c3_r1():
    # [R1/normal] Caracteres não-letra permanecem; letras têm o case invertido
    assert solve('#a@C') == '#A@c'


def test_c4_r1():
    # [R1/normal] Letras maiúsculas devem ser convertidas para minúsculas
    assert solve('AB') == 'ab'


def test_c5_r1():
    # [R1/normal] Mistura de maiúsculas e minúsculas: todas invertidas
    assert solve('aBcDeF') == 'AbCdEf'


def test_c6_r1():
    # [R1/normal] Letra única minúscula é convertida para maiúscula
    assert solve('a') == 'A'


def test_c7_r1():
    # [R1/normal] Letra única maiúscula é convertida para minúscula
    assert solve('Z') == 'z'


def test_c8_r1():
    # [R1/normal] Espaços e pontuação são mantidos enquanto letras são invertidas
    assert solve('Hello, World!') == 'hELLO, wORLD!'


def test_c9_r1():
    # [R1/normal] Símbolos especiais sem letras: string não contém letras, deve ser invertida
    assert solve('#@!$') == '$!@#'


def test_c10_r1():
    # [R1/normal] Dígitos misturados com letras: apenas letras mudam de case, dígitos permanecem
    assert solve('a1B2c3') == 'A1b2C3'


def test_c11_r1():
    # [R1/normal] Espaços entre letras são mantidos e letras invertidas
    assert solve('a b c') == 'A B C'


def test_c12_r1():
    # [R1/normal] String sem letras com espaços deve ser invertida, incluindo espaços
    assert solve('12 34') == '43 21'


def test_c13_r1():
    # [R1/fronteira] String de um único caractere não-letra: não há letras, deve ser invertida (resultado igual)
    assert solve('#') == '#'


def test_c14_r1():
    # [R1/fronteira] String de um único dígito sem letras: invertida (resultado igual)
    assert solve('7') == '7'


def test_c15_r1():
    # [R1/fronteira] String vazia não contém letras e é invertida, resultando em string vazia
    assert solve('') == ''


def test_c16_r1():
    # [R1/fronteira] Fronteira logo abaixo do limite de letras: letra 'a' presente em string de não-letras faz o case ser invertido e não reverter
    assert solve('12a') == '12A'


def test_c17_r1():
    # [R1/fronteira] Fronteira: string com exatamente uma letra entre não-letras é apenas case-invertida, não revertida
    assert solve('1a2') == '1A2'


def test_c18_r1():
    # [R1/fronteira] Fronteira: string sem letras de comprimento par é revertida inteiramente
    assert solve('ab12') == 'AB12'


def test_c19_r1():
    # [R1/fronteira] Fronteira: string sem letras de comprimento ímpar é revertida inteiramente
    assert solve('123') == '321'


def test_c20_r1():
    # [R1/normal] Caracteres acentuados ou não-ASCII com letra: case é invertido
    assert solve('é') == 'É'


def test_c21_r1():
    # [R1/normal] String longa sem letras é revertida corretamente
    assert solve('0123456789') == '9876543210'


def test_c22_r1():
    # [R1/normal] Todas as letras em maiúsculas com símbolos: apenas case invertido, símbolos preservados
    assert solve('A-B-C') == 'a-b-c'


def test_c23_r1():
    # [R1/invalida] Entrada não-string (inteiro) deve gerar erro de tipo
    with pytest.raises(TypeError):
        solve(1234)


def test_c24_r1():
    # [R1/invalida] Entrada None não é string e deve gerar erro
    with pytest.raises(TypeError):
        solve(None)
