"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef162_string_to_md5."""

import math

import pytest

from alvo import string_to_md5


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: 'Hello world' gera o hash MD5 conhecido
    r = string_to_md5('Hello world')
    assert type(r).__name__ == 'str'
    assert r == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c2_r1():
    # [R1/normal] Palavra curta simples em minúsculas
    r = string_to_md5('abc')
    assert type(r).__name__ == 'str'
    assert r == '900150983cd24fb0d6963f7d28e17f72'


def test_c3_r1():
    # [R1/normal] Uma única letra
    r = string_to_md5('a')
    assert type(r).__name__ == 'str'
    assert r == '0cc175b9c0f1b6a831c399e269772661'


def test_c4_r1():
    # [R1/normal] Dígitos numéricos como texto
    r = string_to_md5('12345')
    assert type(r).__name__ == 'str'
    assert r == '827ccb0eea8a706c4c34a16891f84e7b'


def test_c5_r1():
    # [R1/normal] Caracteres especiais e pontuação
    r = string_to_md5('!@#$%')
    assert type(r).__name__ == 'str'
    assert r == '507250b947cc397023a9595001fcf167'


def test_c6_r1():
    # [R1/normal] Espaço em branco simples como conteúdo (não é vazio)
    r = string_to_md5(' ')
    assert type(r).__name__ == 'str'
    assert r == '7215ee9c7d9dc229d2921a40e899ec5f'


def test_c7_r1():
    # [R1/normal] Texto com acentuação UTF-8
    r = string_to_md5('olá')
    assert type(r).__name__ == 'str'
    assert r == 'ab11fa17ff3337a200cb2714dbc2318c'


def test_c8_r1():
    # [R1/normal] Mesmo texto em caixa diferente deve gerar hash diferente
    r = string_to_md5('ABC')
    assert type(r).__name__ == 'str'
    assert r == '902fbdd2b1df0c4f70b4a5d23525e932'


def test_c9_r1():
    # [R1/normal] Frase curta com espaços internos
    r = string_to_md5('foo bar')
    assert type(r).__name__ == 'str'
    assert r == '327b6f07435811239bc47e1544353273'


def test_c10_r1():
    # [R1/normal] Quebra de linha embutida no texto
    r = string_to_md5('linha1\nlinha2')
    assert type(r).__name__ == 'str'
    assert r == '7e32570356d3889f5fb41d64399faa04'


def test_c11_r1():
    # [R1/fronteira] Texto de comprimento 1 (menor entrada não vazia)
    r = string_to_md5('x')
    assert type(r).__name__ == 'str'
    assert r == '9dd4e461268c8034f5c8564e155c67a6'


def test_c12_r1():
    # [R1/fronteira] Texto de dois caracteres logo acima do limite de um
    r = string_to_md5('xy')
    assert type(r).__name__ == 'str'
    assert r == '3e44107170a520582ade522fa73c1d15'


def test_c13_r1():
    # [R1/fronteira] Texto de comprimento 3 com espaço no final
    r = string_to_md5('ab ')
    assert type(r).__name__ == 'str'
    assert r == 'b41cc92f16ecc342798e240cc2396471'


def test_c14_r1():
    # [R1/fronteira] Texto com apenas dois espaços (não vazio)
    r = string_to_md5('  ')
    assert type(r).__name__ == 'str'
    assert r == '23b58def11b45727d3351702515f86af'


def test_c15_r1():
    # [R1/invalida] String vazia deve retornar None (caso de borda da regra)
    r = string_to_md5('')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c16_r1():
    # [R1/normal] Passagem do argumento por palavra-chave text
    r = string_to_md5(text='Hello world')
    assert type(r).__name__ == 'str'
    assert r == '3e25960a79dbc69b674cd4ec67a72c62'


def test_c17_r1():
    # [R1/normal] Palavra-chave text com string vazia retorna None
    r = string_to_md5(text='')
    assert type(r).__name__ == 'NoneType'
    assert r == None


def test_c18_r1():
    # [R1/normal] Texto com a palavra 'python' em minúsculas
    r = string_to_md5('python')
    assert type(r).__name__ == 'str'
    assert r == '23eeeb4347bdd26bfc6b7ee9a3b755dd'


def test_c19_r1():
    # [R1/normal] Texto longo de repetição simples
    r = string_to_md5('aaaaaaaaaa')
    assert type(r).__name__ == 'str'
    assert r == 'e09c80c42fda55f9d992e59ca6b3307d'


def test_c20_r1():
    # [R1/normal] Texto com tab embutido
    r = string_to_md5('a\tb')
    assert type(r).__name__ == 'str'
    assert r == '6f7f0b434651658d5d07ec3764180020'


def test_c21_r1():
    # [R1/normal] Duas entradas distintas curtas para checar que hashes diferem
    r = string_to_md5('abcd')
    assert type(r).__name__ == 'str'
    assert r == 'e2fc714c4727ee9395f324cd2e7f331f'


def test_c22_r1():
    # [R1/normal] Texto numérico curto diferente de '12345'
    r = string_to_md5('123')
    assert type(r).__name__ == 'str'
    assert r == '202cb962ac59075b964b07152d234b70'
