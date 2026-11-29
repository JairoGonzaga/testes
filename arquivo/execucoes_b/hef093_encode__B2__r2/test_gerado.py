"""Testes gerados pela condição B2 (agente v2) para hef093_encode."""

import math

import pytest

from alvo import encode


def test_c1_r1():
    # [R1/normal] Exemplo da docstring: troca caixa e substitui vogais por letra 2 posições à frente (t->T, e->G, s->S, t->T)
    assert encode('test') == 'TGST'


def test_c2_r1():
    # [R1/normal] Exemplo da docstring com espaços e maiúsculas/minúsculas mistas
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_c3_r1():
    # [R1/normal] Vogal minúscula 'a' vira 'c' (a+2) e a caixa é invertida para maiúscula
    assert encode('a') == 'C'


def test_c4_r1():
    # [R1/normal] Vogal maiúscula 'A' vira 'C' e a caixa é invertida para minúscula
    assert encode('A') == 'c'


def test_c5_r1():
    # [R1/normal] Consoante minúscula apenas troca caixa, sem substituição
    assert encode('b') == 'B'


def test_c6_r1():
    # [R1/normal] Consoante maiúscula apenas troca caixa para minúscula
    assert encode('Z') == 'z'


def test_c7_r1():
    # [R1/normal] Vogal 'e' minúscula vira 'g' (e+2) em maiúscula
    assert encode('e') == 'G'


def test_c8_r1():
    # [R1/normal] Vogal 'i' minúscula vira 'k' (i+2) em maiúscula
    assert encode('i') == 'K'


def test_c9_r1():
    # [R1/normal] Vogal 'o' minúscula vira 'q' (o+2) em maiúscula
    assert encode('o') == 'Q'


def test_c10_r1():
    # [R1/normal] Vogal 'u' minúscula vira 'w' (u+2) em maiúscula
    assert encode('u') == 'W'


def test_c11_r1():
    # [R1/normal] Todas as vogais maiúsculas: A->c, E->g, I->k, O->q, U->w
    assert encode('AEIOU') == 'cgkqw'


def test_c12_r1():
    # [R1/normal] Todas as vogais minúsculas: a->C, e->G, i->K, o->Q, u->W
    assert encode('aeiou') == 'CGKQW'


def test_c13_r1():
    # [R1/normal] Consoantes maiúsculas e minúsculas trocam caixa sem alterar letra
    assert encode('bcdFGH') == 'BCDfgh'


def test_c14_r1():
    # [R1/normal] Vogal 'y' não é vogal: apenas troca caixa
    assert encode('y') == 'Y'


def test_c15_r1():
    # [R1/normal] Mensagem com apenas uma palavra composta só de vogais
    assert encode('aeiou') == 'CGKQW'


def test_c16_r1():
    # [R1/normal] Vogais no meio da mensagem são substituídas e a caixa das demais letras é trocada
    assert encode('hello') == 'HGLLQ'


def test_c17_r1():
    # [R1/normal] Mensagem em caixa alta com vogais: cada vogal vira consoante 2 à frente e a caixa vai para minúscula
    assert encode('PYTHON') == 'pytHON'


def test_c18_r1():
    # [R1/fronteira] Mensagem vazia devolve string vazia
    assert encode('') == ''


def test_c19_r1():
    # [R1/fronteira] Mensagem de um único caractere consoante (limite inferior)
    assert encode('Q') == 'q'


def test_c20_r1():
    # [R1/normal] Mensagem de letras repetidas: cada ocorrência de vogal é substituída
    assert encode('aaa') == 'CCC'
