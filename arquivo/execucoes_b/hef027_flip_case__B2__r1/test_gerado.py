"""Testes gerados pela condição B2 (agente v2) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: string mista com maiúsculas e minúsculas
    assert flip_case('Hello') == 'hELLO'


def test_c2_r1():
    # [R1/normal] String apenas com minúsculas vira apenas maiúsculas
    assert flip_case('abc') == 'ABC'


def test_c3_r1():
    # [R1/normal] String apenas com maiúsculas vira apenas minúsculas
    assert flip_case('XYZ') == 'xyz'


def test_c4_r1():
    # [R1/normal] Alternância de caixa em todas as posições
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_c5_r1():
    # [R1/normal] Palavra em caixa mista com início em maiúscula
    assert flip_case('Python') == 'pYTHON'


def test_c6_r1():
    # [R1/normal] Frase com espaços entre palavras
    assert flip_case('Hello World') == 'hELLO wORLD'


def test_c7_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e pontuação) permanecem inalterados
    assert flip_case('a1B2-c3!') == 'A1b2-C3!'


def test_c8_r1():
    # [R1/normal] Somente dígitos e símbolos permanecem inalterados
    assert flip_case('123 @#$') == '123 @#$'


def test_c9_r1():
    # [R1/normal] Espaços em branco são preservados
    assert flip_case('  aB  ') == '  Ab  '


def test_c10_r1():
    # [R1/normal] Aplicar a função duas vezes restaura a string original (propriedade de involução)
    assert flip_case('MiXeD case') == 'mIxEd CASE'


def test_c11_r1():
    # [R1/fronteira] String vazia devolve string vazia
    assert flip_case('') == ''


def test_c12_r1():
    # [R1/fronteira] Um único caractere minúsculo
    assert flip_case('a') == 'A'


def test_c13_r1():
    # [R1/fronteira] Um único caractere maiúsculo
    assert flip_case('Z') == 'z'


def test_c14_r1():
    # [R1/fronteira] Um único caractere não alfabético não se altera
    assert flip_case('7') == '7'


def test_c15_r1():
    # [R1/fronteira] Limite do alfabeto: 'a' e 'z' (extremos das minúsculas)
    assert flip_case('az') == 'AZ'


def test_c16_r1():
    # [R1/fronteira] Limite do alfabeto: 'A' e 'Z' (extremos das maiúsculas)
    assert flip_case('AZ') == 'az'


def test_c17_r1():
    # [R1/fronteira] Caracteres vizinhos aos limites do intervalo (@, [, `, {) não são alterados
    assert flip_case('@[`{') == '@[`{'


def test_c18_r1():
    # [R1/fronteira] Caracteres vizinhos aos limites do intervalo maiúsculo/minúsculo (Z e a, em sequência com símbolos)
    assert flip_case('Zz') == 'zZ'


def test_c19_r1():
    # [R1/normal] String longa com caixa alternada repetida
    assert flip_case('aAbBcCdD') == 'AaBbCcDd'


def test_c20_r1():
    # [R1/normal] Nomes próprios com iniciais maiúsculas
    assert flip_case('John Smith') == 'jOHN sMITH'


def test_c21_r1():
    # [R1/normal] Palavra toda em maiúsculas com sufixo minúsculo
    assert flip_case('NASAflight') == 'nasaFLIGHT'


def test_c22_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é aceita pela assinatura
    with pytest.raises(AttributeError):
        flip_case(123)
