"""Testes gerados pela condição B2 (agente v2) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello' vira 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_c2_r1():
    # [R1/normal] String somente minúscula vira somente maiúscula
    assert flip_case('abc') == 'ABC'


def test_c3_r1():
    # [R1/normal] String somente maiúscula vira somente minúscula
    assert flip_case('XYZ') == 'xyz'


def test_c4_r1():
    # [R1/normal] Alternância de caixa: 'aBc' vira 'AbC'
    assert flip_case('aBc') == 'AbC'


def test_c5_r1():
    # [R1/normal] Palavra com maiúsculas e minúsculas misturadas
    assert flip_case('PyThOn') == 'pYtHoN'


def test_c6_r1():
    # [R1/normal] Frase com espaços é preservada, apenas letras invertidas
    assert flip_case('Hello World') == 'hELLO wORLD'


def test_c7_r1():
    # [R1/normal] Caracteres não alfabéticos (dígitos e pontuação) permanecem inalterados
    assert flip_case('a1b2-C3!') == 'A1B2-c3!'


def test_c8_r1():
    # [R1/normal] Letras acentuadas minúsculas viram maiúsculas acentuadas
    assert flip_case('café') == 'CAFÉ'


def test_c9_r1():
    # [R1/normal] Letras acentuadas maiúsculas viram minúsculas acentuadas
    assert flip_case('ÉCOLE') == 'école'


def test_c10_r1():
    # [R1/normal] Aplicar a função duas vezes restaura a string original (idempotência da inversão dupla)
    assert flip_case('MiXeD case') == 'MiXeD case'


def test_c11_r1():
    # [R1/normal] Somente espaços não possui letras e é retornada igual
    assert flip_case('   ') == '   '


def test_c12_r1():
    # [R1/normal] Somente dígitos não são alterados
    assert flip_case('12345') == '12345'


def test_c13_r1():
    # [R1/normal] Letra única minúscula vira maiúscula
    assert flip_case('a') == 'A'


def test_c14_r1():
    # [R1/normal] Letra única maiúscula vira minúscula
    assert flip_case('Z') == 'z'


def test_c15_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert flip_case('') == ''


def test_c16_r1():
    # [R1/fronteira] Limite inferior do alfabeto minúsculo 'a' vira 'A'
    assert flip_case('a') == 'A'


def test_c17_r1():
    # [R1/fronteira] Limite superior do alfabeto minúsculo 'z' vira 'Z'
    assert flip_case('z') == 'Z'


def test_c18_r1():
    # [R1/fronteira] Limite inferior do alfabeto maiúsculo 'A' vira 'a'
    assert flip_case('A') == 'a'


def test_c19_r1():
    # [R1/fronteira] Limite superior do alfabeto maiúsculo 'Z' vira 'z'
    assert flip_case('Z') == 'z'


def test_c20_r1():
    # [R1/fronteira] Caracteres logo antes e depois do intervalo de letras ('@', '[', '`', '{') não são alterados
    assert flip_case('@[`{') == '@[`{'


def test_c21_r1():
    # [R1/invalida] Entrada que não é string (inteiro) não é suportada pela assinatura
    with pytest.raises(TypeError):
        flip_case(123)


def test_c22_r1():
    # [R1/invalida] Entrada None não é uma string válida
    with pytest.raises(TypeError):
        flip_case(None)
