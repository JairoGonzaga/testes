import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela "soma dos dígitos" (conforme implementado),
#      com desempate estável pela posição original.


def test_r1_exemplo_da_docstring():
    # Exemplo oficial da especificação
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert order_by_points([]) == []


def test_r1_lista_de_um_elemento():
    assert order_by_points([7]) == [7]


def test_r1_retorna_nova_lista_sem_alterar_a_original():
    original = [1, 11, -1, -11, -12]
    copia = list(original)
    resultado = order_by_points(original)
    assert original == copia
    assert resultado is not original


def test_r1_ordena_por_soma_crescente_positivos():
    # somas: 9->9, 10->1, 2->2, 3->3
    assert order_by_points([9, 10, 2, 3]) == [10, 2, 3, 9]


def test_r1_zero_tem_soma_zero_e_vai_para_o_inicio():
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_r1_apenas_zero():
    assert order_by_points([0]) == [0]


def test_r1_multiplos_zeros_preservam_ordem():
    assert order_by_points([0, 0, 0]) == [0, 0, 0]


def test_r1_numeros_multidigitos_somam_todos_os_digitos():
    # 99 -> 18, 18 -> 9, 100 -> 1, 1000 -> 1 (empate com 100)
    assert order_by_points([99, 18, 100, 1000]) == [100, 1000, 18, 99]


def test_r1_lista_ja_ordenada_permanece_igual():
    assert order_by_points([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_lista_em_ordem_decrescente_e_reordenada():
    assert order_by_points([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_r1_inteiros_grandes():
    # 123456789 -> 45, 987654321 -> 45 (empate, preserva ordem)
    # 1000000000 -> 1
    assert order_by_points([123456789, 987654321, 1000000000]) == [
        1000000000, 123456789, 987654321
    ]


# R1 (desempate) — empates preservam o índice original.


def test_r1_desempate_pela_posicao_original_positivos():
    # 3 e 12 têm soma 3; ordem original deve ser mantida
    assert order_by_points([12, 3]) == [12, 3]
    assert order_by_points([3, 12]) == [3, 12]


def test_r1_desempate_pela_posicao_original_com_repetidos():
    assert order_by_points([2, 11, 20, 2]) == [2, 11, 20, 2]


def test_r1_empate_entre_positivo_e_negativo_mantem_ordem():
    # 1 -> soma 1; -1 -> soma -1 (não é empate); usar par com soma igual:
    # 10 -> 1 ; 1 -> 1 : empate, ordem original preservada
    assert order_by_points([10, 1]) == [10, 1]
    assert order_by_points([1, 10]) == [1, 10]


# R1 — Negativos: o sinal é aplicado somente ao primeiro dígito (comportamento atual).


def test_r1_negativo_de_um_digito_soma_negativa():
    # -1 -> [-1] -> soma -1
    assert order_by_points([-1, 0]) == [-1, 0]


def test_r1_negativos_ordenam_com_soma_do_primeiro_digito_negativo():
    # -1 -> -1 ; -2 -> -2 ; -3 -> -3
    assert order_by_points([-1, -2, -3]) == [-3, -2, -1]


def test_r1_negativo_multidigito_usa_sinal_so_no_primeiro_digito():
    # -12 -> [-1, 2] -> soma 1
    # -11 -> [-1, 1] -> soma 0
    # -10 -> [-1, 0] -> soma -1
    assert order_by_points([-12, -11, -10]) == [-10, -11, -12]


def test_r1_negativo_e_positivo_com_mesma_soma_preservam_ordem():
    # -12 -> soma 1 ; 1 -> soma 1 (empate)
    assert order_by_points([1, -12]) == [1, -12]
    assert order_by_points([-12, 1]) == [-12, 1]


def test_r1_exemplo_completo_com_negativos_e_positivos():
    # 1->1, 11->2, -1->-1, -11->0, -12->1
    # ordenado: -1(-1), -11(0), 1(1), -12(1), 11(2)
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_negativo_com_zero():
    # -10 -> -1 ; 0 -> 0
    assert order_by_points([0, -10]) == [-10, 0]


def test_r1_negativos_e_positivos_misturados():
    # 5->5 ; -5->-5 ; 15->6 ; -15->0
    assert order_by_points([5, -5, 15, -15]) == [-5, -15, 15, 5]


# Valores-limite da condição "if n < 0" (fronteira em zero).


def test_r1_limite_logo_abaixo_de_zero():
    assert order_by_points([-1]) == [-1]


def test_r1_limite_exatamente_zero_nao_e_negativo():
    assert order_by_points([0]) == [0]


def test_r1_limite_logo_acima_de_zero():
    assert order_by_points([1]) == [1]


# Entradas de borda e tipos.


def test_r1_tupla_de_entrada_retorna_lista():
    resultado = order_by_points((3, 1, 2))
    assert isinstance(resultado, list)
    assert resultado == [1, 2, 3]


def test_r1_lista_de_inteiros_grandes_negativos():
    # -999 -> [-9, 9, 9] -> soma 9 ; -100 -> [-1,0,0] -> soma -1
    assert order_by_points([-999, -100]) == [-100, -999]


def test_r1_entrada_com_elemento_nao_inteiro_levanta_erro():
    # str(n) de float produz '.', que int() não converte
    with pytest.raises(ValueError):
        order_by_points([1.5])


def test_r1_entrada_com_none_levanta_erro():
    with pytest.raises(TypeError):
        order_by_points([None])


def test_r1_entrada_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        order_by_points(5)
