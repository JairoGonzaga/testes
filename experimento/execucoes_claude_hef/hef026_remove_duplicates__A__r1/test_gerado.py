import pytest
from alvo import remove_duplicates


# R1 — Remover todos os elementos que ocorrem mais de uma vez,
# mantendo a ordem original dos elementos que permanecem.

def test_r1_exemplo_da_docstring():
    # Regra R1: exemplo oficial da especificação
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Regra R1: sem elementos, nada a remover
    assert remove_duplicates([]) == []


def test_r1_sem_duplicatas_retorna_todos_os_elementos():
    # Regra R1: nenhum elemento ocorre mais de uma vez, então todos permanecem
    assert remove_duplicates([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_todos_iguais_retorna_lista_vazia():
    # Regra R1: todos os elementos ocorrem mais de uma vez, então todos são removidos
    assert remove_duplicates([5, 5, 5, 5]) == []


def test_r1_elemento_unico_e_retornado():
    # Regra R1: elemento que ocorre exatamente uma vez deve permanecer
    assert remove_duplicates([7]) == [7]


def test_r1_elemento_duplicado_no_inicio_e_no_fim_e_removido():
    # Regra R1: ocorrências em posições extremas ainda contam como duplicatas
    assert remove_duplicates([1, 2, 3, 1]) == [2, 3]


def test_r1_preserva_ordem_original():
    # Regra R1: a ordem dos elementos restantes deve ser a da entrada
    assert remove_duplicates([4, 1, 3, 2, 1]) == [4, 3, 2]


def test_r1_ordem_nao_e_ordenada_por_valor():
    # Regra R1: não há ordenação; a ordem de entrada é preservada
    assert remove_duplicates([9, 8, 7]) == [9, 8, 7]


def test_r1_remove_todas_as_ocorrencias_de_um_valor_repetido_mais_de_duas_vezes():
    # Regra R1: elementos que ocorrem três ou mais vezes também são removidos
    assert remove_duplicates([2, 2, 2, 3]) == [3]


def test_r1_duplicatas_nao_consecutivas():
    # Regra R1: a remoção independe da posição relativa das ocorrências
    assert remove_duplicates([1, 2, 1, 3, 2, 4]) == [3, 4]


def test_r1_valores_negativos_e_zero():
    # Regra R1: inteiros em geral (incluindo negativos e zero) seguem a mesma regra
    assert remove_duplicates([0, -1, 0, -2, -1]) == [-2]


def test_r1_entrada_nao_e_modificada():
    # Regra R1: a função deve produzir o resultado a partir da entrada, sem alterá-la
    entrada = [1, 2, 3, 2, 4]
    remove_duplicates(entrada)
    assert entrada == [1, 2, 3, 2, 4]
