import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
# mantendo a ordem original dos elementos que permanecem.

def test_r1_exemplo_da_docstring():
    # Verifica o exemplo fornecido na especificação
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_remove_todas_as_ocorrencias_de_elementos_repetidos():
    # Elementos que ocorrem mais de uma vez devem sair por completo
    assert remove_duplicates([1, 1, 2, 2, 3, 3]) == []


def test_r1_mantem_elementos_unicos():
    # Quando não há repetições, a lista deve permanecer igual
    assert remove_duplicates([5, 6, 7]) == [5, 6, 7]


def test_r1_mantem_ordem_original():
    # A ordem relativa dos elementos restantes deve ser preservada
    assert remove_duplicates([4, 1, 3, 1, 2, 4, 5]) == [3, 2, 5]


def test_r1_repeticao_nao_consecutiva():
    # Repetições separadas por outros elementos também devem ser removidas
    assert remove_duplicates([9, 8, 7, 8, 9, 6]) == [7, 6]


def test_r1_remove_repetidos_nao_remove_ocorrencia_unica_intermediaria():
    # Um elemento único entre repetições deve ser mantido
    assert remove_duplicates([2, 2, 5, 3, 3]) == [5]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Valor-limite: entrada vazia
    assert remove_duplicates([]) == []


def test_r1_um_unico_elemento_e_mantido():
    # Valor-limite: lista com apenas um elemento
    assert remove_duplicates([42]) == [42]


def test_r1_todos_os_elementos_iguais_resulta_em_vazio():
    # Valor-limite: todos os elementos idênticos
    assert remove_duplicates([7, 7, 7, 7]) == []


def test_r1_inteiros_negativos_e_zero():
    # Garante o tratamento correto de negativos e zero como inteiros comuns
    assert remove_duplicates([0, -1, 0, -2, -1, 3]) == [-2, 3]


def test_r1_nao_modifica_lista_de_entrada():
    # A entrada não deve ser alterada pela função
    entrada = [1, 2, 3, 2, 4]
    remove_duplicates(entrada)
    assert entrada == [1, 2, 3, 2, 4]
