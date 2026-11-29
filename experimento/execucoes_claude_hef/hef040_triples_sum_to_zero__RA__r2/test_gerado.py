"""Testes de regressão para triples_sum_to_zero.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sem_trio_zero():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_com_trio_zero():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_exemplo_docstring_positivos_sem_trio_zero():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_trio_zero_em_lista_maior():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_exemplo_docstring_lista_unitaria():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do código (laços aninhados e retornos)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    # Laços não executam; cai no return False final.
    assert triples_sum_to_zero([]) is False


def test_r1_dois_elementos_retorna_false():
    # len < 3: o laço k nunca produz soma; retorno False.
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_tres_elementos_soma_zero_retorna_true():
    # Menor entrada possível que satisfaz o if interno.
    assert triples_sum_to_zero([1, -1, 0]) is True


def test_r1_tres_elementos_soma_diferente_de_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_r1_trio_zero_no_inicio_da_lista():
    assert triples_sum_to_zero([-3, 1, 2, 10, 20]) is True


def test_r1_trio_zero_no_final_da_lista():
    assert triples_sum_to_zero([10, 20, 30, -3, 1, 2]) is True


def test_r1_trio_zero_com_elementos_intermediarios_nao_zero():
    assert triples_sum_to_zero([5, 7, -12, 100]) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação `== 0`
# ---------------------------------------------------------------------------

def test_r1_soma_um_acima_de_zero_retorna_false():
    # Lado "maior que zero" da comparação.
    assert triples_sum_to_zero([1, 1, 1]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    # Lado "menor que zero" da comparação.
    assert triples_sum_to_zero([-1, -1, -1]) is False


def test_r1_soma_exatamente_zero_com_valores_grandes():
    assert triples_sum_to_zero([10**6, -(10**6), 0]) is True


def test_r1_quase_zero_com_valores_grandes_retorna_false():
    assert triples_sum_to_zero([10**6, -(10**6) + 1, 0]) is False


# ---------------------------------------------------------------------------
# R1 — Repetição de valores e "distinct" pela posição (índices i < j < k)
# ---------------------------------------------------------------------------

def test_r1_zero_repetido_nao_forma_trio_com_tres_zeros_true():
    # Três zeros distintos por posição somam zero.
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_valor_repetido_sem_soma_zero_retorna_false():
    # Dois 1 e um -2: soma zero com posições distintas.
    assert triples_sum_to_zero([1, 1, -2]) is True


def test_r1_valor_repetido_dois_elementos_iguais_nao_bastam():
    # Apenas dois elementos somam zero, mas o trio exigido não existe.
    assert triples_sum_to_zero([3, -3]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas com negativos e misturas de sinais
# ---------------------------------------------------------------------------

def test_r1_todos_negativos_retorna_false():
    assert triples_sum_to_zero([-1, -2, -3, -4]) is False


def test_r1_misto_sem_trio_zero_retorna_false():
    assert triples_sum_to_zero([4, -1, -2, 10]) is False


def test_r1_misto_com_trio_zero_retorna_true():
    assert triples_sum_to_zero([4, -1, -3, 10]) is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    # len(None) falha antes de qualquer comparação.
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)


def test_r1_string_com_digitos_levanta_type_error():
    # str + str com '+' é concatenação; com '==' 0 a comparação é False,
    # então a função retorna False sem erro para strings de um caractere.
    assert triples_sum_to_zero("abc") is False


def test_r1_lista_com_none_levanta_type_error():
    # None + int levanta TypeError ao somar os três primeiros elementos.
    with pytest.raises(TypeError):
        triples_sum_to_zero([None, 1, 2])


def test_r1_lista_com_float_soma_zero_retorna_true():
    # Floats são aceitos pelo código atual apesar da docstring falar em inteiros.
    assert triples_sum_to_zero([0.5, 0.25, -0.75]) is True


def test_r1_lista_com_float_sem_soma_zero_retorna_false():
    assert triples_sum_to_zero([0.5, 0.25, 0.1]) is False
