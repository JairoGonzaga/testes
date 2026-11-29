"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef027_flip_case."""

import math

import pytest

from alvo import flip_case


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: string mista com maiúsculas e minúsculas
    r = flip_case('Hello')
    assert type(r).__name__ == 'str'
    assert r == 'hELLO'


def test_c2_r1():
    # [R1/normal] String apenas em minúsculas deve virar maiúsculas
    r = flip_case('abc')
    assert type(r).__name__ == 'str'
    assert r == 'ABC'


def test_c3_r1():
    # [R1/normal] String apenas em maiúsculas deve virar minúsculas
    r = flip_case('XYZ')
    assert type(r).__name__ == 'str'
    assert r == 'xyz'


def test_c4_r1():
    # [R1/normal] Alternância de caixa em palavra curta
    r = flip_case('aBc')
    assert type(r).__name__ == 'str'
    assert r == 'AbC'


def test_c5_r1():
    # [R1/normal] Início maiúsculo seguido de minúsculas
    r = flip_case('Python')
    assert type(r).__name__ == 'str'
    assert r == 'pYTHON'


def test_c6_r1():
    # [R1/normal] Texto com espaços entre palavras; espaços permanecem inalterados
    r = flip_case('ab Cd')
    assert type(r).__name__ == 'str'
    assert r == 'AB cD'


def test_c7_r1():
    # [R1/normal] Letras com acento maiúsculas/minúsculas (caixa Unicode)
    r = flip_case('éÇ')
    assert type(r).__name__ == 'str'
    assert r == 'Éç'


def test_c8_r1():
    # [R1/normal] Dígitos e símbolos devem permanecer inalterados
    r = flip_case('a1B2!')
    assert type(r).__name__ == 'str'
    assert r == 'A1b2!'


def test_c9_r1():
    # [R1/normal] Aplicar flip_case duas vezes sobre 'Hello' retorna a string original em alguma forma equivalente; aqui testa-se a segunda inversão sobre a saída 'hELLO'
    r = flip_case('hELLO')
    assert type(r).__name__ == 'str'
    assert r == 'Hello'


def test_c10_r1():
    # [R1/fronteira] String de um único caractere minúsculo
    r = flip_case('a')
    assert type(r).__name__ == 'str'
    assert r == 'A'


def test_c11_r1():
    # [R1/fronteira] String de um único caractere maiúsculo
    r = flip_case('Z')
    assert type(r).__name__ == 'str'
    assert r == 'z'


def test_c12_r1():
    # [R1/fronteira] String vazia deve retornar string vazia
    r = flip_case('')
    assert type(r).__name__ == 'str'
    assert r == ''


def test_c13_r1():
    # [R1/fronteira] String composta somente por caracteres sem caixa (dígitos e espaço)
    r = flip_case('123 ')
    assert type(r).__name__ == 'str'
    assert r == '123 '


def test_c14_r1():
    # [R1/fronteira] Limite do alfabeto: 'a' e 'z' minúsculos, 'A' e 'Z' maiúsculos
    r = flip_case('aZzA')
    assert type(r).__name__ == 'str'
    assert r == 'AzZa'


def test_c15_r1():
    # [R1/fronteira] Caracteres imediatamente fora do alfabeto ASCII ('@', '[', '`', '{') não devem ser alterados
    r = flip_case('@[`{')
    assert type(r).__name__ == 'str'
    assert r == '@[`{'


def test_c16_r1():
    # [R1/normal] Texto com quebra de linha: '\n' é preservado
    r = flip_case('Ab\ncD')
    assert type(r).__name__ == 'str'
    assert r == 'aB\nCd'


def test_c17_r1():
    # [R1/normal] Palavra longa com caixa mista
    r = flip_case('PyThOnIsFuN')
    assert type(r).__name__ == 'str'
    assert r == 'pYtHoNiSfUn'


def test_c18_r1():
    # [R1/normal] Caracteres de pontuação misturados com letras
    r = flip_case('Oi, Tudo?')
    assert type(r).__name__ == 'str'
    assert r == 'oI, tUDO?'


def test_c19_r1():
    # [R1/normal] Letra 'ß' (sem equivalente simples em maiúscula ASCII) junto a letras comuns
    r = flip_case('aßB')
    assert type(r).__name__ == 'str'
    assert r == 'ASSb'


def test_c22_r1():
    # [R1/invalida] Entrada do tipo bytes fora do domínio da assinatura (tipo str)
    r = flip_case(b'Ab')
    assert type(r).__name__ == 'bytes'
    assert r == b'aB'


def test_c23_r1():
    # [R1/normal] String longa repetitiva para verificar consistência em múltiplos caracteres
    r = flip_case('aAbBcCdD')
    assert type(r).__name__ == 'str'
    assert r == 'AaBbCcDd'


def test_c24_r1():
    # [R1/normal] Espaços no início e fim são preservados
    r = flip_case('  Ok  ')
    assert type(r).__name__ == 'str'
    assert r == '  oK  '
