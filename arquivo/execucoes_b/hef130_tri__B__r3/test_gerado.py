"""Testes gerados pela condição B (agente) para hef130_tri."""

import math

import pytest

from alvo import tri


def test_c1_r1():
    # [R1/normal] Exemplo da especificação: tri(3) deve retornar [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2, 8]


def test_c2_r1():
    # [R1/fronteira] Caso mínimo n=0: a lista deve conter apenas o primeiro termo tri(0)=1
    assert tri(0) == [1]


def test_c3_r1():
    # [R1/normal] n=1: a lista deve conter os dois primeiros termos [1, 3], onde tri(1)=3 e tri(0)=1
    assert tri(1) == [1, 3]


def test_c4_r1():
    # [R1/normal] n=2: termo par tri(2)=1+2/2=2 deve aparecer na lista como terceiro elemento
    assert tri(2) == [1, 3, 2]


def test_c5_r1():
    # [R1/normal] n=4: a lista deve conter os primeiros n+1=5 termos, incluindo tri(4)=3 (termo par)
    assert tri(4) == [1, 3, 2, 8, 3]


def test_c6_r1():
    # [R1/normal] Valor de n par com tri(n)=1+n/2: para n=6, o termo tri(6)=1+3=4 deve estar na posição 6 da lista
    assert tri(6) == [1, 3, 2, 8, 3, 15, 4]
