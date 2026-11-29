"""Testes gerados pela condição B2 (agente v2) para hef132_is_nested."""

import math

import pytest

from alvo import is_nested


def test_c1_r1():
    # [R1/normal] Par aninhado simples '[[]]' deve retornar True
    assert is_nested('[[]]') == True


def test_c2_r1():
    # [R1/normal] Sequência longa com desbalanceamento à direita e à esquerda deve retornar False (exemplo da especificação)
    assert is_nested('[]]]]]]][[[[[]') == False


def test_c3_r1():
    # [R1/normal] Pares consecutivos sem aninhamento '[][]' deve retornar False
    assert is_nested('[][]') == False


def test_c4_r1():
    # [R1/normal] Par único '[]' sem aninhamento deve retornar False
    assert is_nested('[]') == False


def test_c5_r1():
    # [R1/normal] Aninhamento com par interno vazio seguido de par externo '[[][]]' deve retornar True
    assert is_nested('[[][]]') == True


def test_c6_r1():
    # [R1/normal] Subsequência válida aninhada seguida de abertura solta '[[]][[' deve retornar True
    assert is_nested('[[]][[') == True


def test_c7_r1():
    # [R1/normal] Aninhamento profundo de três níveis '[[[]]]' deve retornar True
    assert is_nested('[[[]]]') == True


def test_c8_r1():
    # [R1/normal] Aninhamento no meio de um texto com colchetes extras '[]][[]]' deve retornar True
    assert is_nested('[]][[]]') == True


def test_c9_r1():
    # [R1/normal] Dois pares aninhados em sequência '[[]][[]]' deve retornar True
    assert is_nested('[[]][[]]') == True


def test_c10_r1():
    # [R1/normal] Apenas aberturas sem fechamento '[[[[' não possui subsequência válida aninhada, deve retornar False
    assert is_nested('[[[[') == False


def test_c11_r1():
    # [R1/normal] Apenas fechamentos '[]]]' não possui subsequência válida aninhada, deve retornar False
    assert is_nested(']]]]') == False


def test_c12_r1():
    # [R1/normal] Sequência de pares independentes sem aninhamento '[][][]' deve retornar False
    assert is_nested('[][][]') == False


def test_c13_r1():
    # [R1/normal] Par aninhado precedido de fechamento inválido ']][[]]' deve retornar True
    assert is_nested(']][[]]') == True


def test_c14_r1():
    # [R1/normal] Aninhamento de dois níveis com conteúdo extra '[[]][]' deve retornar True
    assert is_nested('[[]][]') == True


def test_c15_r1():
    # [R1/normal] Aninhamento com par exterior depois de par interior independente '[][[]]' deve retornar True
    assert is_nested('[][[]]') == True


def test_c16_r1():
    # [R1/fronteira] Entrada vazia não possui par aninhado, deve retornar False
    assert is_nested('') == False


def test_c17_r1():
    # [R1/fronteira] Um único colchete de abertura não forma subsequência válida, deve retornar False
    assert is_nested('[') == False


def test_c18_r1():
    # [R1/fronteira] Um único colchete de fechamento não forma subsequência válida, deve retornar False
    assert is_nested(']') == False


def test_c19_r1():
    # [R1/fronteira] Limite inferior do aninhamento: exatamente dois colchetes abertos e fechados aninhados '[[]]' já retorna True (mesmo caso de C1, verificado pela regra no limite mínimo com par externo e interno)
    assert is_nested('[[]]') == True


def test_c20_r1():
    # [R1/fronteira] Limite logo abaixo do aninhamento: '[]' com um par apenas não é aninhado, deve retornar False (contraponto ao limite de C19)
    assert is_nested('[]') == False


def test_c21_r1():
    # [R1/invalida] Entrada não-string (inteiro) deve levantar exceção, pois a regra define entrada como string de colchetes
    with pytest.raises(TypeError):
        is_nested(123)


def test_c22_r1():
    # [R1/invalida] Entrada None deve levantar exceção por não ser string
    with pytest.raises(TypeError):
        is_nested(None)
