import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela soma dos dígitos (com dígitos de números negativos
#      considerados em módulo) e, em caso de empate, pela posição original na lista.


def test_r1_exemplo_da_docstring():
    # Caso de exemplo explícito na especificação.
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caso de exemplo explícito na especificação.
    assert order_by_points([]) == []


def test_r1_lista_com_um_elemento_permanece_igual():
    assert order_by_points([7]) == [7]


def test_r1_ordena_por_soma_dos_digitos_crescente():
    # somas: 12 -> 3, 5 -> 5, 40 -> 4, 100 -> 1
    assert order_by_points([12, 5, 40, 100]) == [100, 12, 40, 5]


def test_r1_desempate_pela_posicao_original():
    # 10 e 100 têm soma 1; 1 e 10 também empatam em soma 1 com 10 e 100.
    # Empate entre 10 e 100 (soma 1) -> mantém ordem original: 10 antes de 100.
    assert order_by_points([100, 10]) == [100, 10]
    assert order_by_points([10, 100]) == [10, 100]


def test_r1_desempate_preserva_ordem_relativa_dos_iguais():
    # Todos com soma 3: 3, 12, 21, 30 -> ordem original preservada.
    assert order_by_points([21, 3, 30, 12]) == [21, 3, 30, 12]


def test_r1_negativos_usam_soma_dos_digitos_em_modulo():
    # -12 tem soma 3 (1+2), igual à de 3; -1 tem soma 1.
    assert order_by_points([3, -12, -1]) == [-1, 3, -12]


def test_r1_sinal_nao_altera_soma_dos_digitos():
    # 19 e -19 têm a mesma soma (10): desempate pela posição original.
    assert order_by_points([19, -19]) == [19, -19]
    assert order_by_points([-19, 19]) == [-19, 19]


def test_r1_zero_tem_soma_zero_e_vem_primeiro():
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_r1_lista_com_duplicados_mantem_ordem_original_entre_iguais():
    # Dois 2 (soma 2) e um 11 (soma 2): ordem original entre eles.
    assert order_by_points([11, 2, 2]) == [11, 2, 2]
