import pytest

from alvo import count_distinct_characters


# R1 — Contar caracteres distintos, ignorando maiúsculas/minúsculas.

def test_r1_exemplo_da_docstring_xyzXYZ():
    # Exemplo explícito da docstring: 'x','y','z' e suas versões maiúsculas
    # contam como 3 caracteres distintos.
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_exemplo_da_docstring_jerry():
    # Exemplo explícito da docstring: 'j','e','r','y' -> 4 distintos.
    assert count_distinct_characters('Jerry') == 4


def test_r1_string_vazia_retorna_zero():
    # Limite: string sem caracteres não possui caracteres distintos.
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere_retorna_um():
    # Limite: um único caractere é um caractere distinto.
    assert count_distinct_characters('a') == 1


def test_r1_caractere_repetido_conta_uma_vez():
    # Caracteres repetidos contam apenas uma vez.
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_maiusculas_e_minusculas_sao_equivalentes():
    # Ignorar caixa: 'A' e 'a' são o mesmo caractere.
    assert count_distinct_characters('aA') == 1
    assert count_distinct_characters('AaBbCc') == 3


def test_r1_todos_os_caracteres_distintos():
    # Todos diferentes (ignorando caixa): contagem igual ao tamanho.
    assert count_distinct_characters('abcdef') == 6


def test_r1_caixa_mista_com_repeticoes():
    # Combinação de caixa mista e repetições.
    assert count_distinct_characters('Hello') == 4  # h, e, l, o


def test_r1_nao_letras_tambem_sao_contados():
    # Caracteres não alfabéticos (dígitos, espaços, símbolos) também são caracteres.
    assert count_distinct_characters('a1 a1') == 3  # 'a', '1', ' '
