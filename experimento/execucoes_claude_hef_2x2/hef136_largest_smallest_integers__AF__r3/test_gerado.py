import pytest
from alvo import largest_smallest_integers


# R1 — Retorna (a, b): a = maior negativo, b = menor positivo; None quando ausente.

def test_r1_exemplo_docstring_sem_negativos():
    # Exemplo da docstring: não há negativos, então a é None; menor positivo é 1.
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_r1_lista_vazia_retorna_none_none():
    # Exemplo da docstring: sem negativos nem positivos.
    assert largest_smallest_integers([]) == (None, None)


def test_r1_apenas_zero_retorna_none_none():
    # Exemplo da docstring: zero não é positivo nem negativo.
    assert largest_smallest_integers([0]) == (None, None)


def test_r1_apenas_negativos_retorna_maior_negativo_e_none():
    # Há negativos, mas nenhum positivo: b deve ser None.
    assert largest_smallest_integers([-3, -1, -7]) == (-1, None)


def test_r1_negativos_e_positivos_retorna_maior_negativo_e_menor_positivo():
    # Caso misto: a = maior negativo (-1), b = menor positivo (2).
    assert largest_smallest_integers([-5, 3, -1, 8, 2, -9]) == (-1, 2)


def test_r1_um_unico_negativo_e_um_unico_positivo():
    assert largest_smallest_integers([-4, 6]) == (-4, 6)


def test_r1_zero_nao_conta_como_negativo_nem_positivo():
    # Zero misturado com negativos e positivos não deve alterar o resultado.
    assert largest_smallest_integers([0, -2, 0, 5, 0]) == (-2, 5)


def test_r1_apenas_positivos_retorna_none_e_menor_positivo():
    assert largest_smallest_integers([10, 4, 7]) == (None, 4)


def test_r1_fronteira_menos_um_e_um_sao_considerados():
    # Valores-limite: -1 é o maior negativo possível e 1 o menor positivo possível.
    assert largest_smallest_integers([-1, 1]) == (-1, 1)


def test_r1_fronteira_maior_negativo_entre_muitos_negativos():
    # 'a' deve ser o maior (mais próximo de zero) dos negativos.
    assert largest_smallest_integers([-100, -50, -2, -75]) == (-2, None)


def test_r1_fronteira_menor_positivo_entre_muitos_positivos():
    # 'b' deve ser o menor dos positivos.
    assert largest_smallest_integers([100, 50, 2, 75]) == (None, 2)


def test_r1_lista_com_apenas_zeros_retorna_none_none():
    assert largest_smallest_integers([0, 0, 0]) == (None, None)


def test_r1_valores_repetidos_nao_alteram_resultado():
    assert largest_smallest_integers([-3, -3, 2, 2, -1, -1, 4, 4]) == (-1, 2)
