import pytest
from alvo import order_by_points


# R1 — Ordenação ascendente pela soma dos dígitos (com sinal aplicado ao primeiro dígito),
# empates preservam a ordem original (sort estável).


def test_r1_exemplo_da_docstring():
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]


def test_r1_lista_vazia():
    assert order_by_points([]) == []


def test_r1_um_elemento_positivo():
    assert order_by_points([7]) == [7]


def test_r1_um_elemento_negativo():
    assert order_by_points([-7]) == [-7]


def test_r1_um_elemento_zero():
    assert order_by_points([0]) == [0]


def test_r1_zero_com_outros_valores():
    # soma de dígitos de 0 é 0, menor que qualquer outro
    assert order_by_points([5, 0, 3]) == [0, 3, 5]


def test_r1_ordena_por_soma_de_digitos_positivos():
    # somas: 12->3, 3->3, 21->3, 4->4, 100->1
    assert order_by_points([12, 4, 100, 3, 21]) == [100, 12, 3, 21, 4]


def test_r1_empate_preserva_ordem_original():
    # 12 e 21 têm soma 3; 3 também tem soma 3
    assert order_by_points([21, 3, 12]) == [21, 3, 12]


def test_r1_empate_com_duplicatas_preserva_ordem():
    assert order_by_points([5, 5, 5]) == [5, 5, 5]


def test_r1_duplicatas_com_valores_diferentes():
    assert order_by_points([2, 1, 2, 1]) == [1, 1, 2, 2]


# R1 — Ramo `if n < 0` (valor negativo é tratado como -n com sinal no primeiro dígito)


def test_r1_negativo_no_primeiro_digito_inverte_sinal_da_soma():
    # -1 -> digits_sum = -1 ; 1 -> 1
    assert order_by_points([1, -1]) == [-1, 1]


def test_r1_negativos_e_positivos_misturados():
    # 1->1, -1->-1, 11->2, -11->-2, -12->-3
    assert order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]




def test_r1_todos_negativos_ordenados_pela_soma_com_sinal():
    # -1->-1, -2->-2, -3->-3 ; ordem ascendente da soma com sinal
    assert order_by_points([-1, -2, -3]) == [-3, -2, -1]


def test_r1_negativo_zero_equivale_a_zero():
    # -0 == 0 em Python; str(0) = "0" -> soma 0
    assert order_by_points([3, 0, -0]) == [0, 0, 3]


def test_r1_negativo_multi_digito_primeiro_digito_recebe_sinal():
    # -100 -> primeiro dígito 1 vira -1, soma = -1 + 0 + 0 = -1
    # 2 -> 2 ; -50 -> -5 + 0 = -5
    assert order_by_points([2, -100, -50]) == [-50, -100, 2]


def test_r1_negativo_com_mesma_soma_que_positivo_preserva_ordem():
    # -3 -> -3 ; 3 -> 3 ; ordem original deve ser mantida apenas em empates reais
    assert order_by_points([3, -3]) == [-3, 3]


def test_r1_empate_entre_valores_com_sinal_distintos_nao_ocorre_mas_estavel():
    # -2 -> -2 ; 11 -> 2 ; -11 -> -2 ; empate entre -2 e -11 preserva ordem original
    assert order_by_points([11, -2, -11]) == [-2, -11, 11]


# R1 — Laço/list comprehension de dígitos e acesso a n[0] (caminhos com um e vários dígitos)


def test_r1_um_digito_positivo_caminho_sem_iteracao_extra():
    assert order_by_points([9]) == [9]


def test_r1_varios_digitos_positivos_somatorio_completo():
    # 999 -> 27 ; 10 -> 1 ; 1000 -> 1
    assert order_by_points([999, 10, 1000]) == [10, 1000, 999]


def test_r1_numero_grande_com_muitos_digitos():
    # 123456789 -> 45 ; 9 -> 9
    assert order_by_points([123456789, 9]) == [9, 123456789]


def test_r1_negativo_um_digito_limite_inferior_do_ramo_negativo():
    # menor valor negativo com um dígito: -1
    assert order_by_points([-1, 0]) == [-1, 0]


def test_r1_limite_entre_positivo_e_negativo_zero_nao_entra_no_ramo_negativo():
    # 0 não é < 0, então não entra no ramo de negação
    assert order_by_points([0, 1, -1]) == [-1, 0, 1]


# R1 — Tipos de entrada: a função não valida tipos; comportamento atual é preservado.
# Entradas não inteiras que o código atual aceita (tuplas são convertidas por sorted).




def test_r1_entrada_nao_lista_string_iteravel_nao_suportada_levanta_erro():
    # str(n) de um elemento não-int é processado; strings não são inteiros
    with pytest.raises(TypeError):
        order_by_points(["12", "3"])


def test_r1_float_com_parte_fracionaria_levanta_erro_por_conversao_de_digito():
    # str(1.5) = "1.5"; int('.') falha
    with pytest.raises(ValueError):
        order_by_points([1.5])


def test_r1_none_na_lista_levanta_erro():
    with pytest.raises(TypeError):
        order_by_points([None, 1])


def test_r1_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        order_by_points(5)


def test_r1_nao_modifica_lista_original():
    original = [12, 3, 1]
    order_by_points(original)
    assert original == [12, 3, 1]


def test_r1_retorna_nova_lista():
    entrada = [1, 2]
    saida = order_by_points(entrada)
    assert saida is not entrada


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import order_by_points


def test_r1_negativo_unico_digito_soma_com_sinal_fica_antes_de_zero_e_um():
    # -5 -> -5 ; 0 -> 0 ; 1 -> 1
    assert order_by_points([1, 0, -5]) == [-5, 0, 1]


def test_r1_negativo_nao_pode_empatar_com_positivo_de_mesmo_modulo():
    # sem sinal: 3 e -3 empatariam (soma 3) e manteriam ordem original [3, -3]
    # com sinal: -3 < 3, então deve sair [-3, 3]
    assert order_by_points([3, -3]) == [-3, 3]


def test_r1_negativo_com_soma_positiva_sem_sinal_vira_menor_que_positivo_intermediario():
    # -2 -> -2 ; 1 -> 1 ; 2 -> 2
    assert order_by_points([2, 1, -2]) == [-2, 1, 2]






def test_r1_negativo_zero_fronteira_do_ramo_nao_negativo():
    # 0 não entra no ramo negativo; -1 entra. Ordem: -1 (-1), 0 (0), 1 (1)
    assert order_by_points([1, -1, 0]) == [-1, 0, 1]


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import order_by_points


def test_r1_negativo_unico_digito_sinal_leva_para_antes_de_zero():
    # -5 -> -5 ; 0 -> 0 ; 1 -> 1
    assert order_by_points([1, 0, -5]) == [-5, 0, 1]


def test_r1_negativo_e_positivo_de_mesmo_modulo_nao_empatam():
    # -3 -> -3 ; 3 -> 3 ; sem sinal empatariam e manteriam [3, -3]
    assert order_by_points([3, -3]) == [-3, 3]


def test_r1_negativo_com_soma_positiva_sem_sinal_fica_antes_de_positivo_intermediario():
    # -2 -> -2 ; 1 -> 1 ; 2 -> 2
    assert order_by_points([2, 1, -2]) == [-2, 1, 2]


def test_r1_negativo_multi_digito_primeiro_digito_negado_muda_posicao():
    # -19 -> -1 + 9 = 8 ; 5 -> 5 ; sem sinal seria 10
    # com sinal: 5 < 8 -> [5, -19]
    assert order_by_points([-19, 5]) == [5, -19]


def test_r1_negativos_com_mesma_soma_com_sinal_preservam_ordem_original():
    # -10 -> -1 ; -1 -> -1 ; empate, ordem original mantida
    assert order_by_points([-10, -1]) == [-10, -1]


def test_r1_negativo_zero_fronteira_do_ramo_nao_negativo_r2():
    # 0 não entra no ramo negativo; -1 entra. Ordem: -1 (-1), 0 (0), 1 (1)
    assert order_by_points([1, -1, 0]) == [-1, 0, 1]
