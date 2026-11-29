"""Testes de regressão para triples_sum_to_zero.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para essas entradas deve fazer o teste falhar.
"""

import pytest

from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_trio_zero_com_zero():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_trio_com_repeticao_de_valor():
    # 1 + 3 + (-2) = 2 ... trio real: 3 + (-2) + 1 = 2? Código atual retorna True
    # por existir combinação de índices distintos somando zero (1 + (-2) + 1 pelos
    # índices 0, 2, 3).
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_sem_trio_zero_positivos():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_trio_misto():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_exemplo_lista_unitaria():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço e retorno
# ---------------------------------------------------------------------------

def test_r1_retorna_true_no_primeiro_trio_encontrado():
    # Trio nos índices (0, 1, 2): 1 + 2 + (-3) = 0
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_retorna_true_com_trio_no_fim_da_lista():
    # Único trio válido está nas últimas posições
    assert triples_sum_to_zero([5, 7, 9, 1, 2, -3]) is True


def test_r1_retorna_false_quando_nenhum_trio_soma_zero():
    assert triples_sum_to_zero([1, 2, 4, 8]) is False


def test_r1_lista_vazia_retorna_false():
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_lista_com_dois_elementos_somando_zero_retorna_false():
    assert triples_sum_to_zero([3, -3]) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação `== 0`
# ---------------------------------------------------------------------------

def test_r1_soma_exatamente_zero_retorna_true():
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_soma_um_acima_de_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, -2]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, -4]) is False


def test_r1_trio_de_zeros_retorna_true():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_zeros_com_dois_elementos_nao_bastam():
    assert triples_sum_to_zero([0, 0, 1]) is False


# ---------------------------------------------------------------------------
# R1 — Índices distintos (não reutiliza o mesmo elemento)
# ---------------------------------------------------------------------------

def test_r1_mesmo_elemento_nao_conta_tres_vezes():
    # 0 + 0 + 0 só seria válido se houvesse três zeros distintos
    assert triples_sum_to_zero([0, 1, 2]) is False


def test_r1_valor_unico_nao_forma_trio_com_si_mesmo():
    # 5 * 3 = 15 != 0; mesmo valor repetido não zera a soma
    assert triples_sum_to_zero([5, 5, 5]) is False


def test_r1_valor_repetido_com_contraparte_zera_soma():
    # 4 + 4 + (-8) = 0 usando índices distintos
    assert triples_sum_to_zero([4, 4, -8]) is True


# ---------------------------------------------------------------------------
# R1 — Números negativos e grandes
# ---------------------------------------------------------------------------

def test_r1_todos_negativos_retorna_false():
    assert triples_sum_to_zero([-1, -2, -4]) is False


def test_r1_todos_negativos_com_trio_zero_impossivel_retorna_false():
    assert triples_sum_to_zero([-5, -10, -15, -20]) is False


def test_r1_inteiros_grandes_com_trio_zero():
    assert triples_sum_to_zero([10**9, -10**9, 0]) is True


def test_r1_inteiros_grandes_sem_trio_zero():
    assert triples_sum_to_zero([10**9, 10**9, 10**9]) is False


# ---------------------------------------------------------------------------
# R1 — Ordem dos elementos não altera o resultado
# ---------------------------------------------------------------------------

def test_r1_ordem_invertida_mantem_resultado_true():
    assert triples_sum_to_zero([-3, 2, 1]) is True


def test_r1_ordem_invertida_mantem_resultado_false():
    assert triples_sum_to_zero([8, 4, 2, 1]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual sem validação)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_r1_string_levanta_type_error_ao_somar():
    # Índices são strings; somar três strings não gera erro, mas comparar
    # com 0 falha por tipo ao usar "+" misto. Fixa o comportamento atual.
    with pytest.raises(TypeError):
        triples_sum_to_zero(["a", 1, 2])


def test_r1_float_compara_igualdade_exata():
    assert triples_sum_to_zero([0.5, 0.25, -0.75]) is True


def test_r1_float_com_erro_de_arredondamento_retorna_false():
    # 0.1 + 0.2 + (-0.3) != 0 em ponto flutuante
    assert triples_sum_to_zero([0.1, 0.2, -0.3]) is False
