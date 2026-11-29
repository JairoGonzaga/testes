import pytest
from alvo import pairs_sum_to_zero


# R1 — Retorna True se existirem dois elementos distintos (posições diferentes)
# na lista cuja soma seja zero; caso contrário, retorna False.

# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_docstring_sem_par_com_zero():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_sem_par_com_duplicata():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_docstring_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_existe_par_que_soma_zero():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_docstring_lista_unitaria():
    assert pairs_sum_to_zero([1]) is False


# --- Casos adicionais derivados da regra R1 ---

def test_r1_par_simples_positivo_negativo():
    assert pairs_sum_to_zero([3, -3]) is True


def test_r1_par_no_inicio_da_lista():
    assert pairs_sum_to_zero([5, -5, 10]) is True


def test_r1_par_no_fim_da_lista():
    assert pairs_sum_to_zero([10, 20, -20]) is True


def test_r1_par_nao_adjacente():
    assert pairs_sum_to_zero([1, 9, 4, -4, 2]) is True


def test_r1_lista_vazia_sem_elementos_distintos():
    assert pairs_sum_to_zero([]) is False


def test_r1_zero_isolado_nao_forma_par():
    # Um único zero não constitui dois elementos distintos.
    assert pairs_sum_to_zero([0]) is False


def test_r1_dois_zeros_formam_par_valido():
    # Dois elementos distintos (posições diferentes) com valor 0 somam zero.
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_com_outros_numeros_sem_par():
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False


def test_r1_elemento_nao_pode_somar_consigo_mesmo():
    # 0 somado a si mesmo é zero, mas é um único elemento; o par precisa ser distinto.
    assert pairs_sum_to_zero([0, 5, 7]) is False


def test_r1_somente_negativos_sem_par():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_par_de_negativos_nao_soma_zero():
    assert pairs_sum_to_zero([-4, -4]) is False


def test_r1_multiplos_pares_validos():
    assert pairs_sum_to_zero([1, -1, 2, -2]) is True


def test_r1_valores_grandes():
    assert pairs_sum_to_zero([10**12, -(10**12)]) is True


def test_r1_valores_grandes_sem_par():
    assert pairs_sum_to_zero([10**12, -(10**12) + 1]) is False


@pytest.mark.parametrize("entrada", [
    [1, 2, 3],
    [4, 5, 6, 7],
    [100],
])
def test_r1_listas_sem_par_parametrizadas(entrada):
    assert pairs_sum_to_zero(entrada) is False


@pytest.mark.parametrize("entrada", [
    [1, -1],
    [-7, 7, 3],
    [0, 0, 9],
])
def test_r1_listas_com_par_parametrizadas(entrada):
    assert pairs_sum_to_zero(entrada) is True
