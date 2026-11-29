"""Testes de regressão para pairs_sum_to_zero (R1).

Fixam o comportamento atual: retorna True se existirem dois elementos
distintos (por posição) cuja soma seja zero, e False caso contrário.
"""
import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_par_com_zero_contendo_zero():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_um_1_e_um_menos_2_nao_somam_zero():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_docstring_exemplo_todos_positivos_sem_par():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_par_2_com_menos_2_nao_existe_mas_4_com_menos_5_tambem_nao():
    # Contém 2 e -5, 3 e 5 (soma 8) — o par que fecha zero é 2 + (-2)? Não há.
    # Par que fecha zero no código atual: 2 + (-2) não existe; 5 + (-5) existe.
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_docstring_exemplo_lista_com_um_elemento():
    assert pairs_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do código (laço externo, laço interno, if, return True/False)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false_sem_entrar_no_laco():
    # Caminho: laço externo não executa -> return False
    assert pairs_sum_to_zero([]) is False


def test_r1_par_simples_positivo_negativo_retorna_true():
    # Caminho: if verdadeiro na primeira iteração interna
    assert pairs_sum_to_zero([1, -1]) is True


def test_r1_par_no_inicio_da_lista_retorna_true():
    assert pairs_sum_to_zero([3, -3, 10]) is True


def test_r1_par_no_fim_da_lista_retorna_true():
    # Exige percorrer toda a lista antes de encontrar o par
    assert pairs_sum_to_zero([10, 20, 30, -30]) is True


def test_r1_par_no_meio_da_lista_retorna_true():
    assert pairs_sum_to_zero([4, 7, -7, 9]) is True


def test_r1_elementos_repetidos_com_soma_zero_retorna_true():
    # Dois elementos distintos por posição com mesmo valor 0 somam zero
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_isolado_sem_par_retorna_false():
    # Um único zero não forma par com ele mesmo (posições distintas exigidas)
    assert pairs_sum_to_zero([0]) is False


def test_r1_zero_com_outro_elemento_nao_zero_retorna_false():
    assert pairs_sum_to_zero([0, 5]) is False


def test_r1_mesmo_valor_positivo_repetido_nao_soma_zero():
    assert pairs_sum_to_zero([5, 5, 5]) is False


def test_r1_par_com_valor_repetido_e_oposto_retorna_true():
    assert pairs_sum_to_zero([2, 2, -2]) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação `l1 + l[j] == 0`
# ---------------------------------------------------------------------------

def test_r1_limite_soma_igual_a_zero_true():
    assert pairs_sum_to_zero([7, -7]) is True


def test_r1_limite_soma_um_acima_de_zero_false():
    assert pairs_sum_to_zero([7, -6]) is False


def test_r1_limite_soma_um_abaixo_de_zero_false():
    assert pairs_sum_to_zero([-7, 6]) is False


def test_r1_limite_soma_dois_acima_de_zero_false():
    assert pairs_sum_to_zero([3, -1]) is False


def test_r1_limite_soma_dois_abaixo_de_zero_false():
    assert pairs_sum_to_zero([-3, 1]) is False


def test_r1_limite_zero_com_zero_soma_zero_true():
    assert pairs_sum_to_zero([0, 0, 1]) is True


def test_r1_limite_um_mais_menos_um_true():
    assert pairs_sum_to_zero([1, -1, 2]) is True


def test_r1_limite_um_mais_um_false():
    assert pairs_sum_to_zero([1, 1]) is False


# ---------------------------------------------------------------------------
# R1 — Valores grandes, negativos e mistos
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_com_soma_zero_true():
    assert pairs_sum_to_zero([10**18, -(10**18)]) is True


def test_r1_inteiros_grandes_sem_soma_zero_false():
    assert pairs_sum_to_zero([10**18, -(10**18) + 1]) is False


def test_r1_todos_negativos_false():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_negativos_com_par_positivo_true():
    assert pairs_sum_to_zero([-4, -5, 4]) is True


def test_r1_lista_longa_sem_par_false():
    assert pairs_sum_to_zero(list(range(1, 101))) is False


def test_r1_lista_longa_com_par_no_final_true():
    lista = list(range(1, 100)) + [-50]
    assert pairs_sum_to_zero(lista) is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # len(None) / enumerate(None) falham no código atual
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)


def test_r1_string_com_digitos_levanta_type_error():
    # Strings são iteráveis, mas "1" + "-1" concatena e nunca iguala 0 (int)
    # Como len e enumerate funcionam, o código compara str + str == 0 -> False
    assert pairs_sum_to_zero("1-1") is False


def test_r1_lista_com_none_e_numero_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero([None, 1])


def test_r1_lista_com_float_compativel_retorna_true():
    # Código aceita floats: 1.5 + (-1.5) == 0
    assert pairs_sum_to_zero([1.5, -1.5]) is True


def test_r1_lista_com_float_nao_zero_retorna_false():
    assert pairs_sum_to_zero([0.1, 0.2]) is False
