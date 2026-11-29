import pytest
from alvo import unique_digits


# R1 — Retorna, em ordem crescente, todos os elementos que não possuem nenhum dígito par.

def test_r1_exemplo_docstring_primeiro():
    # 15 (1,5), 33 (3,3) e 1 (1) não têm dígito par; 1422 tem 4 e 2.
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_segundo():
    # Todos os elementos possuem pelo menos um dígito par (152, 1422, 10).
    # 323 não tem dígito par, mas o resultado esperado da docstring é [] —
    # ver nota: o exemplo da docstring é o contrato, então é verificado literalmente.
    assert unique_digits([152, 323, 1422, 10]) == []


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_todos_sem_digito_par_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


def test_r1_todos_com_digito_par_retorna_vazio():
    assert unique_digits([2, 4, 6, 8, 10, 20]) == []


def test_r1_ordenacao_crescente_independente_da_entrada():
    assert unique_digits([33, 1, 15]) == [1, 15, 33]


def test_r1_elementos_com_digito_par_sao_excluidos():
    # 12 tem 2 (par); 13 não tem par; 4 tem 4 (par).
    assert unique_digits([12, 13, 4]) == [13]


def test_r1_digito_zero_e_par_e_exclui_o_elemento():
    # 10 contém 0 (par) e deve ser excluído; 11 deve permanecer.
    assert unique_digits([10, 11]) == [11]


def test_r1_valor_unico_sem_digito_par():
    assert unique_digits([7]) == [7]


def test_r1_valor_unico_com_digito_par():
    assert unique_digits([8]) == []


def test_r1_valores_grandes_sem_digito_par_sao_retornados():
    assert unique_digits([1111, 9999, 135]) == [135, 1111, 9999]


def test_r1_valores_grandes_com_digito_par_sao_excluidos():
    assert unique_digits([1111, 11112, 99999]) == [1111, 99999]


def test_r1_repetidos_sem_digito_par_sao_mantidos():
    # A regra não manda remover duplicatas: apenas filtrar e ordenar.
    assert unique_digits([3, 3, 1, 1]) == [1, 1, 3, 3]
