import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela soma dos dígitos (com desempate pelo índice original)

def test_r1_exemplo_da_docstring():
    # Exemplo explícito da especificação
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo explícito da especificação
    assert order_by_points([]) == []


def test_r1_ordena_pela_soma_dos_digitos_crescente():
    # Somas: 5 -> 5, 12 -> 3, 3 -> 3, 21 -> 3... usando valores positivos simples
    # 19 (soma 10), 2 (soma 2), 100 (soma 1)
    assert order_by_points([19, 2, 100]) == [100, 2, 19]


def test_r1_soma_dos_digitos_considera_valor_absoluto_do_sinal():
    # O sinal não altera a soma dos dígitos: -12 e 12 têm soma 3
    # Ordem esperada: soma 1 (100), soma 3 (-12 e 12 pelo índice), soma 10 (19)
    assert order_by_points([19, -12, 100, 12]) == [100, -12, 12, 19]


def test_r1_desempate_pelo_indice_original_quando_somas_iguais():
    # 3 e 12 têm soma 3; devem manter a ordem relativa original
    assert order_by_points([12, 3]) == [12, 3]
    assert order_by_points([3, 12]) == [3, 12]


def test_r1_desempate_preserva_indice_com_sinais_diferentes():
    # -1 e 1 têm soma 1; a ordem original deve ser mantida
    assert order_by_points([1, -1]) == [1, -1]
    assert order_by_points([-1, 1]) == [-1, 1]


def test_r1_elemento_unico_retorna_mesmo_elemento():
    assert order_by_points([7]) == [7]


def test_r1_zero_tem_soma_zero_e_vem_primeiro():
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_r1_nao_altera_lista_original():
    entrada = [19, 2, 100]
    copia = list(entrada)
    order_by_points(entrada)
    assert entrada == copia
