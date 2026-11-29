import pytest

from alvo import count_distinct_characters


# R1 — Conta caracteres distintos, sem diferenciar maiúsculas de minúsculas.

def test_r1_exemplo_da_docstring_xyzXYZ():
    # Exemplo explícito da docstring: 'x','y','z' são os mesmos que 'X','Y','Z'.
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_exemplo_da_docstring_jerry():
    # Exemplo explícito da docstring: J, e, r, y -> 4 distintos (r aparece duas vezes).
    assert count_distinct_characters('Jerry') == 4


def test_r1_string_vazia_sem_caracteres():
    # Fronteira: sem caracteres, não há nenhum distinto.
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere():
    # Fronteira: um único caractere conta como 1 distinto.
    assert count_distinct_characters('a') == 1


def test_r1_caracteres_todos_iguais():
    # Repetições do mesmo caractere contam apenas uma vez.
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_todos_caracteres_diferentes():
    # Sem repetições, o número de distintos é igual ao tamanho da string.
    assert count_distinct_characters('abcdef') == 6


def test_r1_maiusculas_e_minusculas_sao_equivalentes():
    # Mesma letra em caixas diferentes conta como um único caractere distinto.
    assert count_distinct_characters('aA') == 1


def test_r1_ignora_caixa_em_todas_as_letras():
    # Todas as letras aparecem nas duas caixas: 26 letras distintas (regardless of case).
    assert count_distinct_characters('abcdefghijklmnopqrstuvwxyz'
                                     'ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 26


def test_r1_mistura_de_caixa_com_repeticao():
    # 'Hello': H/h, e, l, o -> 4 distintos, considerando caixa e repetições.
    assert count_distinct_characters('Hello') == 4
