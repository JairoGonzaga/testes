"""Testes gerados pela condição B2 (agente v2) para hef161_solve."""

import math

import pytest

from alvo import solve


def test_c1_r1():
    # [R1/normal] String sem letras (apenas dígitos) deve ser invertida
    assert solve('1234') == '4321'


def test_c2_r1():
    # [R1/normal] Todas as letras minúsculas devem virar maiúsculas
    assert solve('ab') == 'AB'


def test_c3_r1():
    # [R1/normal] Caracteres não letra são mantidos e letras têm caixa invertida
    assert solve('#a@C') == '#A@c'


def test_c4_r1():
    # [R1/normal] Todas as letras maiúsculas devem virar minúsculas
    assert solve('AB') == 'ab'


def test_c5_r1():
    # [R1/normal] Mistura de caixas em palavra completa é totalmente invertida
    assert solve('HeLLo') == 'hEllO'


def test_c6_r1():
    # [R1/normal] Espaços e pontuação são mantidos, letras invertidas
    assert solve('Hello, World!') == 'hELLO, wORLD!'


def test_c7_r1():
    # [R1/normal] Símbolos isolados sem letras devem ser invertidos como string
    assert solve('#@!') == '!@#'


def test_c8_r1():
    # [R1/normal] Dígitos e símbolos sem letras são invertidos por completo
    assert solve('a1b2c3') == 'A1B2C3'


def test_c9_r1():
    # [R1/normal] String sem letras com espaços é revertida
    assert solve('12 34') == '43 21'


def test_c10_r1():
    # [R1/normal] Letra única minúscula vira maiúscula
    assert solve('a') == 'A'


def test_c11_r1():
    # [R1/normal] Letra única maiúscula vira minúscula
    assert solve('Z') == 'z'


def test_c12_r1():
    # [R1/normal] Caracteres acentuados/não-ASCII mantêm sua correta inversão de caixa
    assert solve('aé') == 'AÉ'


def test_c13_r1():
    # [R1/normal] Letras alternadas com símbolos mantêm símbolos e invertem letras
    assert solve('a-b-C') == 'A-B-c'


def test_c14_r1():
    # [R1/fronteira] String vazia: não há letras, deve devolver string vazia (reversão de vazio)
    assert solve('') == ''


def test_c15_r1():
    # [R1/fronteira] Um único dígito sem letras é mantido (reversão de um caractere)
    assert solve('7') == '7'


def test_c16_r1():
    # [R1/fronteira] Um único símbolo sem letras é mantido
    assert solve('#') == '#'


def test_c17_r1():
    # [R1/fronteira] Uma única letra de cada lado do limite letra/não-letra: 'a' vira 'A' e espaço permanece
    assert solve(' a ') == ' A '


def test_c18_r1():
    # [R1/fronteira] Limite entre sem-letras e com-letra: mesma entrada com um caractere de letra no fim
    assert solve('12a') == '12A'


def test_c19_r1():
    # [R1/fronteira] Texto de letras apenas com espaço no meio: string com letra não é revertida
    assert solve('a b') == 'A B'


def test_c20_r1():
    # [R1/invalida] Entrada não-string (inteiro) não é um valor válido para a função
    with pytest.raises(TypeError):
        solve(1234)
