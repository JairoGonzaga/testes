import pytest

from alvo import count_distinct_characters


# R1 — Contar caracteres distintos, ignorando diferenças de maiúsculas/minúsculas.

def test_r1_exemplo_da_docstring_xyzXYZ():
    # Exemplo explícito da docstring: 'x','y','z' são os mesmos que 'X','Y','Z'.
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_exemplo_da_docstring_jerry():
    # Exemplo explícito da docstring: J, e, r, y -> 4 distintos (r aparece duas vezes).
    assert count_distinct_characters('Jerry') == 4


def test_r1_string_vazia_retorna_zero():
    # Fronteira: sem caracteres, não há nenhum distinto.
    assert count_distinct_characters('') == 0


def test_r1_um_unico_caractere_retorna_um():
    # Fronteira inferior não vazia.
    assert count_distinct_characters('a') == 1


def test_r1_caractere_repetido_conta_como_um():
    # Repetições do mesmo caractere não aumentam a contagem.
    assert count_distinct_characters('aaaaaa') == 1


def test_r1_todos_distintos_minusculos():
    assert count_distinct_characters('abcdef') == 6


def test_r1_maiusculas_e_minusculas_sao_equivalentes():
    # Ignora caixa: 'aA' tem apenas um caractere distinto.
    assert count_distinct_characters('aA') == 1


def test_r1_caixa_mista_mesmo_caractere_conta_uma_vez():
    assert count_distinct_characters('AaBbCc') == 3


def test_r1_caixa_nao_altera_contagem_de_letras_distintas():
    # Mesma sequência com caixa diferente deve dar o mesmo resultado.
    assert count_distinct_characters('HeLLo') == count_distinct_characters('hello')


def test_r1_contagem_inclui_nao_letras_como_caracteres():
    # Dígitos e símbolos são caracteres e devem ser contados como distintos.
    assert count_distinct_characters('a1!') == 3


def test_r1_espacos_sao_caracteres_distintos():
    # Espaço é um caractere como qualquer outro.
    assert count_distinct_characters('a b') == 3
