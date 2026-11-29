import pytest
from alvo import incr_list


# R1 — Retorna uma lista com cada elemento incrementado em 1.

def test_r1_exemplo_da_docstring_simples():
    # Verifica o primeiro exemplo da docstring.
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_com_repeticoes_e_valor_grande():
    # Verifica o segundo exemplo da docstring (inclui valores repetidos e 123).
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caso-limite: lista sem elementos. Nenhum elemento a incrementar.
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    # Caso-limite: um único elemento deve ser incrementado em 1.
    assert incr_list([0]) == [1]


def test_r1_incrementa_zero_para_um():
    # Fronteira do valor zero: 0 vira 1.
    assert incr_list([0, 0, 0]) == [1, 1, 1]


def test_r1_incremento_de_numeros_negativos():
    # Valores negativos também devem ser incrementados em 1.
    assert incr_list([-1, -5, 0, 4]) == [0, -4, 1, 5]


def test_r1_preserva_tamanho_da_lista():
    # Cada elemento corresponde a exatamente um elemento de saída.
    entrada = [7, 8, 9, 10]
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_preserva_ordem_dos_elementos():
    # A posição de cada elemento deve ser mantida após o incremento.
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_incrementa_cada_elemento_exatamente_uma_vez():
    # Cada elemento é incrementado em exatamente 1 (não mais, não menos).
    entrada = [10, 20, 30]
    saida = incr_list(entrada)
    assert all(s - e == 1 for s, e in zip(saida, entrada))
