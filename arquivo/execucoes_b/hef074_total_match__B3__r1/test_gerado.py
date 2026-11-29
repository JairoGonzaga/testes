"""Testes gerados pela condição B3 (oráculo verificado por execução) para hef074_total_match."""

import math

import pytest

from alvo import total_match


def test_c1_r1():
    # [R1/normal] Duas listas vazias: ambas têm 0 caracteres, empate, retorna a primeira (vazia)
    r = total_match([], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c2_r1():
    # [R1/normal] Primeira lista vazia, segunda com caracteres: primeira tem menos caracteres e deve ser retornada
    r = total_match([], ['abc'])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c3_r1():
    # [R1/normal] Segunda lista vazia, primeira com caracteres: segunda tem menos caracteres e deve ser retornada
    r = total_match(['abc'], [])
    assert type(r).__name__ == 'list'
    assert r == []


def test_c4_r1():
    # [R1/normal] Primeira lista com menos caracteres totais que a segunda
    r = total_match(['a'], ['ab', 'c'])
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c5_r1():
    # [R1/normal] Segunda lista com menos caracteres totais que a primeira
    r = total_match(['ab', 'c'], ['a'])
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c6_r1():
    # [R1/normal] Exemplo da docstring: 'hi'+'admin' (7) vs 'hI'+'Hi' (4); segunda menor
    r = total_match(['hi', 'admin'], ['hI', 'Hi'])
    assert type(r).__name__ == 'list'
    assert r == ['hI', 'Hi']


def test_c7_r1():
    # [R1/normal] Exemplo da docstring: primeira lista tem 7 caracteres e segunda tem 2+2+5+7=16; primeira menor
    r = total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project'])
    assert type(r).__name__ == 'list'
    assert r == ['hi', 'admin']


def test_c8_r1():
    # [R1/normal] Exemplo da docstring: primeira 7 caracteres, segunda 2+2+2=6; segunda menor
    r = total_match(['hi', 'admin'], ['hI', 'hi', 'hi'])
    assert type(r).__name__ == 'list'
    assert r == ['hI', 'hi', 'hi']


def test_c9_r1():
    # [R1/normal] Exemplo da docstring: primeira 1 caractere, segunda 5 caracteres; primeira menor
    r = total_match(['4'], ['1', '2', '3', '4', '5'])
    assert type(r).__name__ == 'list'
    assert r == ['4']


def test_c10_r1():
    # [R1/normal] Listas com caracteres diferentes mas mesmo total de caracteres (empate): retorna a primeira
    r = total_match(['ab'], ['a', 'bc'])
    assert type(r).__name__ == 'list'
    assert r == ['ab']


def test_c11_r1():
    # [R1/normal] Empate entre duas listas distintas com mesmo total: retorna a primeira, não a segunda
    r = total_match(['xyz'], ['abc'])
    assert type(r).__name__ == 'list'
    assert r == ['xyz']


def test_c12_r1():
    # [R1/fronteira] Empate de 1 caractere cada: primeira deve ser retornada
    r = total_match(['a'], ['b'])
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c13_r1():
    # [R1/fronteira] Diferença mínima de um caractere: primeira com 2, segunda com 1 (segunda menor)
    r = total_match(['ab'], ['c'])
    assert type(r).__name__ == 'list'
    assert r == ['c']


def test_c14_r1():
    # [R1/fronteira] Diferença mínima de um caractere: primeira com 1, segunda com 2 (primeira menor)
    r = total_match(['a'], ['bc'])
    assert type(r).__name__ == 'list'
    assert r == ['a']


def test_c15_r1():
    # [R1/fronteira] Strings vazias dentro das listas contam zero caracteres; listas com total igual a zero são empate
    r = total_match(['', ''], [''])
    assert type(r).__name__ == 'list'
    assert r == ['', '']


def test_c16_r1():
    # [R1/fronteira] Strings vazias em uma lista e um caractere na outra: lista com total zero é menor
    r = total_match(['', ''], ['a'])
    assert type(r).__name__ == 'list'
    assert r == ['', '']


def test_c17_r1():
    # [R1/normal] Diferença de caracteres com maiúsculas e minúsculas: contagem é de caracteres, não de igualdade de conteúdo
    r = total_match(['AB'], ['cd', 'e'])
    assert type(r).__name__ == 'list'
    assert r == ['AB']


def test_c18_r1():
    # [R1/normal] Muitas strings pequenas na primeira lista versus poucas strings longas na segunda; compara soma total, não quantidade de itens
    r = total_match(['a', 'b', 'c', 'd'], ['xyz'])
    assert type(r).__name__ == 'list'
    assert r == ['xyz']


def test_c19_r1():
    # [R1/normal] Caracteres especiais e espaços contam como caracteres
    r = total_match(['a b'], ['!!'])
    assert type(r).__name__ == 'list'
    assert r == ['!!']


def test_c20_r1():
    # [R1/normal] Listas com várias strings de tamanhos variados; segunda tem menos caracteres totais
    r = total_match(['abcd', 'ef'], ['g', 'h', 'i'])
    assert type(r).__name__ == 'list'
    assert r == ['g', 'h', 'i']


def test_c21_r1():
    # [R1/normal] Primeira lista com uma única string longa; segunda com várias curtas somando mais caracteres
    r = total_match(['abcdef'], ['a', 'b', 'c', 'd', 'e', 'f', 'g'])
    assert type(r).__name__ == 'list'
    assert r == ['abcdef']


def test_c22_r1():
    # [R1/normal] Mesma lista passada nas duas posições: empate, retorna a primeira
    r = total_match(['ab', 'c'], ['ab', 'c'])
    assert type(r).__name__ == 'list'
    assert r == ['ab', 'c']


def test_c23_r1():
    # [R1/invalida] Entrada inválida: argumento não-lista na primeira posição (fora do domínio; comportamento não definido pelas regras, mantido apenas como verificação de tipo a critério da implementação)
    r = total_match('abc', ['a'])
    assert type(r).__name__ == 'list'
    assert r == ['a']
