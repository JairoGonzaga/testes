"""Testes de regressão para pairs_sum_to_zero.

Fixam o comportamento atual da função. Qualquer alteração que mude o
resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Retorna True se existirem dois elementos DISTINTOS (por posição) cuja
#      soma seja zero; caso contrário, False.
# ---------------------------------------------------------------------------

# Exemplos da docstring


def test_r1_exemplo_docstring_sem_par_com_zero():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_sem_par_com_duplicado():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_docstring_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_existe_par_zero():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_docstring_lista_unitaria():
    assert pairs_sum_to_zero([1]) is False


# Caminho: laço externo e interno não executam (lista vazia)


def test_r1_lista_vazia_retorna_false():
    assert pairs_sum_to_zero([]) is False


# Caminho: if verdadeiro na primeira comparação (i=0, j=1)


def test_r1_par_nas_primeiras_posicoes_retorna_true():
    assert pairs_sum_to_zero([3, -3, 10]) is True


# Caminho: par encontrado com o par no fim da lista (último j do último i)


def test_r1_par_nas_ultimas_posicoes_retorna_true():
    assert pairs_sum_to_zero([1, 2, 3, 4, -4]) is True


# Caminho: par encontrado com i avançado (laço externo iterando)


def test_r1_par_envolvendo_indice_intermediario_retorna_true():
    assert pairs_sum_to_zero([5, 1, 7, -1, 9]) is True


# Caminho: nenhum par -> laço percorre tudo e retorna False


def test_r1_nenhum_par_percorre_toda_lista_retorna_false():
    assert pairs_sum_to_zero([1, 2, 4, 8, 16]) is False


# Distinção por posição: o mesmo elemento não pode formar par consigo mesmo


def test_r1_zero_sozinho_nao_forma_par_retorna_false():
    assert pairs_sum_to_zero([0]) is False


def test_r1_dois_zeros_formam_par_retorna_true():
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_unico_com_outros_elementos_retorna_false():
    assert pairs_sum_to_zero([0, 1, 2, 3]) is False


def test_r1_zero_repetido_com_outros_elementos_retorna_true():
    assert pairs_sum_to_zero([0, 5, 0]) is True


# Valores-limite da comparação `l1 + l[j] == 0`


def test_r1_soma_um_acima_de_zero_retorna_false():
    assert pairs_sum_to_zero([2, -1]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    assert pairs_sum_to_zero([-2, 1]) is False


def test_r1_soma_exatamente_zero_retorna_true():
    assert pairs_sum_to_zero([2, -2]) is True


def test_r1_soma_zero_com_sinais_invertidos_retorna_true():
    assert pairs_sum_to_zero([-7, 7]) is True


# Ordem dos elementos não deve importar para a existência do par


def test_r1_par_em_ordem_inversa_retorna_true():
    assert pairs_sum_to_zero([-4, 1, 4]) is True


def test_r1_par_em_ordem_direta_retorna_true():
    assert pairs_sum_to_zero([4, 1, -4]) is True


# Inteiros grandes e negativos


def test_r1_inteiros_grandes_com_par_retorna_true():
    assert pairs_sum_to_zero([10**12, 3, -(10**12)]) is True


def test_r1_inteiros_negativos_sem_par_retorna_false():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_todos_negativos_com_par_impossivel_retorna_false():
    assert pairs_sum_to_zero([-5, -10, -15]) is False


# Entradas com elementos repetidos sem soma zero


def test_r1_duplicados_sem_soma_zero_retorna_false():
    assert pairs_sum_to_zero([3, 3, 3, 3]) is False


# Tipos de retorno: a função devolve booleanos literais


def test_r1_retorno_e_booleano_true():
    assert type(pairs_sum_to_zero([1, -1])) is bool


def test_r1_retorno_e_booleano_false():
    assert type(pairs_sum_to_zero([1, 2])) is bool


# Entradas inválidas: o código não as trata explicitamente, então a
# exceção propagada é o comportamento atual.


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero([1, "a", -1])
