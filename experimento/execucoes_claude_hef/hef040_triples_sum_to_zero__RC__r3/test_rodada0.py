"""Testes de regressão para triples_sum_to_zero.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_terno_zero():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_com_terno_zero_e_repeticao_de_valor():
    # 1 + 3 + (-2) == 2 ; 1 + (-2) + 1 == 0 -> True
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_positivos_sem_terno_zero():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_com_terno_zero_misto():
    # 2 + (-5) + 3 == 0 -> True
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_lista_de_um_elemento():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Retorno é booleano estrito (True/False), não truthy
# ---------------------------------------------------------------------------

def test_r1_retorno_e_bool_true():
    assert type(triples_sum_to_zero([-1, 0, 1])) is bool


def test_r1_retorno_e_bool_false():
    assert type(triples_sum_to_zero([1, 2, 3])) is bool


# ---------------------------------------------------------------------------
# R1 — Caminho do "return True" dentro do laço triplo
# ---------------------------------------------------------------------------

def test_r1_terno_no_inicio_da_lista():
    # i=0, j=1, k=2
    assert triples_sum_to_zero([-1, 0, 1, 5]) is True


def test_r1_terno_no_fim_da_lista():
    assert triples_sum_to_zero([5, 7, -3, -2, 1]) is True


def test_r1_terno_com_indices_nao_consecutivos():
    # 3 + 2 + (-5) == 0 nas posições 0, 2, 4 de [3, 9, 2, 8, -5]
    assert triples_sum_to_zero([3, 9, 2, 8, -5]) is True


def test_r1_terno_com_ultimo_elemento_envolvido_apenas():
    # Única combinação que fecha zero envolve o último índice
    assert triples_sum_to_zero([1, 2, 4, -6]) is True


# ---------------------------------------------------------------------------
# R1 — Caminho do "return False" após esgotar o laço
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_lista_com_dois_zeros_e_nao_ha_terno():
    assert triples_sum_to_zero([0, 0, 1]) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação `== 0`
# ---------------------------------------------------------------------------

def test_r1_soma_um_acima_de_zero_retorna_false():
    # 1 + 1 + (-1) == 1 -> não é zero
    assert triples_sum_to_zero([1, 1, -1]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    # -1 + -1 + 1 == -1 -> não é zero
    assert triples_sum_to_zero([-1, -1, 1]) is False


def test_r1_soma_exatamente_zero_com_valores_pequenos():
    assert triples_sum_to_zero([-1, 0, 1]) is True


def test_r1_terno_de_todos_zeros():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_terno_zeros_com_quarto_elemento_nao_zero():
    assert triples_sum_to_zero([0, 0, 0, 5]) is True


def test_r1_quase_terno_zero_por_um_falha():
    # Todos os ternos somam diferente de zero
    assert triples_sum_to_zero([1, 2, 3, 4, 5]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas com negativos, grandes magnitudes e repetições
# ---------------------------------------------------------------------------

def test_r1_todos_negativos_sem_terno_zero():
    assert triples_sum_to_zero([-1, -2, -3, -4]) is False


def test_r1_todos_negativos_com_soma_impossivel_de_zero():
    assert triples_sum_to_zero([-5, -10, -20]) is False


def test_r1_inteiros_grandes_com_terno_zero():
    big = 10**12
    assert triples_sum_to_zero([big, -big, 0]) is True


def test_r1_inteiros_grandes_sem_terno_zero():
    big = 10**12
    assert triples_sum_to_zero([big, big, big]) is False


def test_r1_valor_repetido_nao_forma_terno_se_so_ha_dois_exemplares():
    # Apenas duas ocorrências de 2: 2 + 2 + x == 0 exigiria x == -4, ausente
    assert triples_sum_to_zero([2, 2, 5]) is False


def test_r1_valor_repetido_forma_terno_com_tres_ocorrencias():
    assert triples_sum_to_zero([0, 0, 0]) is True


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada não inteiros (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_floats_que_somam_zero_retornam_true():
    assert triples_sum_to_zero([0.5, 1.5, -2.0]) is True


def test_r1_floats_sem_terno_zero_retornam_false():
    assert triples_sum_to_zero([0.5, 1.5, 2.0]) is False


def test_r1_tupla_e_aceita_como_sequencia():
    assert triples_sum_to_zero((1, 3, -2, 1)) is True




def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, None, 2])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)
