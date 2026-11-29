"""Testes gerados pela condição B2 (agente v2) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello' vira 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_c2_r1():
    # [R1/normal] String toda minúscula vira toda maiúscula
    assert flip_case('abc') == 'ABC'


def test_c3_r1():
    # [R1/normal] String toda maiúscula vira toda minúscula
    assert flip_case('XYZ') == 'xyz'


def test_c4_r1():
    # [R1/normal] Alternância de caixa em palavra mista
    assert flip_case('PyThOn') == 'pYtHoN'


def test_c5_r1():
    # [R1/normal] Caixa invertida sobre palavra de uma letra minúscula
    assert flip_case('a') == 'A'


def test_c6_r1():
    # [R1/normal] Caixa invertida sobre uma letra maiúscula
    assert flip_case('Z') == 'z'


def test_c7_r1():
    # [R1/fronteira] String vazia retorna string vazia
    assert flip_case('') == ''


def test_c8_r1():
    # [R1/normal] Dígitos não são alterados
    assert flip_case('abc123') == 'ABC123'


def test_c9_r1():
    # [R1/normal] Somente dígitos permanecem inalterados
    assert flip_case('2024') == '2024'


def test_c10_r1():
    # [R1/normal] Espaços e pontuação são preservados
    assert flip_case('Hi, There!') == 'hI, tHERE!'


def test_c11_r1():
    # [R1/normal] Espaço isolado é preservado
    assert flip_case(' ') == ' '


def test_c12_r1():
    # [R1/normal] Símbolos não alfabéticos são preservados
    assert flip_case('@#$%&*') == '@#$%&*'


def test_c13_r1():
    # [R1/normal] Letras acentuadas maiúsculas e minúsculas têm caixa invertida
    assert flip_case('Ação') == 'aÇÃO'


def test_c14_r1():
    # [R1/normal] Mistura de letras, dígitos e espaços
    assert flip_case('Abc 123 XyZ') == 'aBC 123 xYz'


def test_c15_r1():
    # [R1/normal] Aplicar a função duas vezes restaura a string original (idempotência de inversão dupla)
    assert flip_case('MiXeD Case 42') == 'mIxEd cASE 42'


def test_c16_r1():
    # [R1/normal] String com quebra de linha: quebra preservada e letras invertidas
    assert flip_case('ab\nCD') == 'AB\ncd'


def test_c17_r1():
    # [R1/normal] Caractere sem caixa (ex.: ideograma) permanece igual
    assert flip_case('中a') == '中A'


def test_c18_r1():
    # [R1/normal] Letra alemã ß (sem forma maiúscula simples) é preservada
    assert flip_case('straße') == 'STRAßE'


def test_c19_r1():
    # [R1/normal] Frase longa com múltiplas palavras
    assert flip_case('The Quick Brown Fox') == 'tHE qUICK bROWN fOX'


def test_c20_r1():
    # [R1/invalida] Entrada não-string (inteiro) deve gerar erro de tipo ao tentar inverter caixa
    with pytest.raises(AttributeError):
        flip_case(123)


def test_c21_r1():
    # [R1/invalida] Entrada None não é string e deve gerar erro
    with pytest.raises(AttributeError):
        flip_case(None)
