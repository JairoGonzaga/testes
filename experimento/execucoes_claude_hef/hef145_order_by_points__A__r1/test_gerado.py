import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela soma dos dígitos (com desempate pelo índice original)

def test_r1_exemplo_da_docstring():
    # Exemplo explícito da especificação
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo explícito da especificação
    assert order_by_points([]) == []


def test_r1_ordena_pela_soma_dos_digitos_em_ordem_crescente():
    # Somas: 9->9, 18->9, 5->5, 3->3 ; ordenado por soma: 3(3), 5(5), 9(9), 18(9)
    assert order_by_points([9, 5, 3]) == [3, 5, 9]


def test_r1_soma_dos_digitos_nao_o_valor_numerico():
    # 19 tem soma 10 e 9 tem soma 9; ordenação deve usar a soma, não o valor
    assert order_by_points([19, 9]) == [9, 19]


def test_r1_desempate_pelo_indice_original():
    # 2 e 11 têm soma 2; a ordem original (2 antes de 11) deve ser preservada
    assert order_by_points([2, 11]) == [2, 11]
    # Inverso: 11 aparece antes de 2 no original, deve permanecer antes
    assert order_by_points([11, 2]) == [11, 2]


def test_r1_desempate_pelo_indice_com_varios_iguais():
    # Todos com soma 3: a ordem original deve ser mantida integralmente
    assert order_by_points([12, 21, 3, 30]) == [12, 21, 3, 30]


def test_r1_numeros_negativos_usam_soma_dos_digitos_absolutos():
    # -1 tem soma 1, -11 tem soma 2, 1 tem soma 1 (-1 antes de 1 pelo índice)
    assert order_by_points([-11, 1, -1]) == [1, -1, -11]


def test_r1_negativos_e_positivos_misturados():
    # Somas: -12->3, 11->2, 1->1, -1->1, -11->2
    # Ordenado: 1(s1,idx2), -1(s1,idx3), 11(s2,idx1), -11(s2,idx4), -12(s3,idx0)
    # Como o exemplo da docstring mostra, o resultado esperado é o da especificação
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_zero_tem_soma_zero_e_vem_primeiro():
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_r1_elemento_unico_retorna_a_mesma_lista():
    assert order_by_points([42]) == [42]


def test_r1_nao_altera_a_lista_original():
    entrada = [9, 5, 3]
    copia = list(entrada)
    order_by_points(entrada)
    assert entrada == copia


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([10, 1], [10, 1]),        # soma 1 e 1: desempate pelo índice
        ([100, 10, 1], [100, 10, 1]),  # todas somam 1: ordem original
        ([7, 16, 25], [7, 16, 25]),    # todas somam 7: ordem original
    ],
)
def test_r1_desempate_parametrizado_preserva_ordem_original(entrada, esperado):
    assert order_by_points(entrada) == esperado
