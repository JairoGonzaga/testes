import pytest
from alvo import unique_digits


# R1 — Retorna, em ordem crescente, todos os elementos que não possuem nenhum
# dígito par. Lista vazia de entrada resulta em lista vazia.

def test_r1_exemplo_docstring_primeiro():
    # Exemplo da docstring: 15 (1,5), 33 (3,3) e 1 não têm dígito par; 1422 tem.
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_segundo():
    # Todos os números possuem ao menos um dígito par.
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_sem_digito_par():
    assert unique_digits([1, 3, 5, 7, 9, 11]) == [1, 3, 5, 7, 9, 11]


def test_r1_todos_com_digito_par():
    assert unique_digits([2, 4, 6, 8, 10, 20]) == []


def test_r1_ordenacao_crescente_independe_da_entrada():
    # Entrada desordenada deve sair em ordem crescente.
    assert unique_digits([33, 1, 15, 99, 7]) == [1, 7, 15, 33, 99]


def test_r1_resultado_em_ordem_crescente_com_mistura():
    resultado = unique_digits([555, 13, 2, 71, 1234, 9])
    assert resultado == sorted(resultado)
    assert resultado == [9, 13, 71, 555]


def test_r1_numero_com_um_digito_par_e_excluido():
    # 12 contém o dígito 2 (par), logo deve ser excluído.
    assert unique_digits([12, 13]) == [13]


def test_r1_digito_zero_e_par_e_exclui_o_numero():
    # 0 é dígito par; 10 e 100 devem ser excluídos.
    assert unique_digits([10, 100, 101, 3]) == [3]


def test_r1_valor_limite_um():
    # 1 é o menor inteiro positivo e não tem dígito par.
    assert unique_digits([1]) == [1]


def test_r1_valor_unico_com_digito_par():
    assert unique_digits([8]) == []


def test_r1_elementos_duplicados_sao_preservados_e_ordenados():
    # A regra não manda remover duplicatas; apenas ordenar e filtrar.
    assert unique_digits([33, 1, 33, 1]) == [1, 1, 33, 33]


def test_r1_numero_grande_sem_digito_par():
    assert unique_digits([13579, 97531]) == [13579, 97531]


def test_r1_numero_grande_com_digito_par_no_fim():
    assert unique_digits([13579, 135791, 135792]) == [13579, 135791]
