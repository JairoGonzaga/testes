"""Testes de regressão para triples_sum_to_zero (fixam o comportamento atual)."""

import pytest

from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_sem_triplas_retorna_false():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_2_triplas_com_repeticao_de_valor_retorna_true():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_3_todos_positivos_retorna_false():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_4_lista_com_varios_elementos_retorna_true():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_exemplo_5_lista_unitaria_retorna_false():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 - Caminhos do código (laços aninhados e retorno)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    # Laço externo não executa; cai no return False.
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    # Menos de três elementos: o laço mais interno nunca executa.
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_lista_com_dois_elementos_somando_zero_retorna_false():
    assert triples_sum_to_zero([3, -3]) is False


def test_r1_tres_elementos_somando_zero_retorna_true():
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_tres_elementos_nao_somando_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_r1_tripla_no_inicio_da_lista_retorna_true():
    assert triples_sum_to_zero([1, 2, -3, 10, 20]) is True


def test_r1_tripla_no_fim_da_lista_retorna_true():
    assert triples_sum_to_zero([10, 20, 1, 2, -3]) is True


def test_r1_tripla_no_meio_da_lista_retorna_true():
    assert triples_sum_to_zero([10, 1, 2, -3, 20]) is True


def test_r1_tripla_formada_por_elementos_nao_adjacentes_retorna_true():
    assert triples_sum_to_zero([4, 100, -1, 200, -3]) is True


def test_r1_soma_zero_com_dois_elementos_e_zero_na_terceira_posicao_retorna_true():
    # Caso em que o terceiro elemento é zero e os outros dois somam zero.
    assert triples_sum_to_zero([5, 0, -5]) is True


def test_r1_tres_zeros_retorna_true():
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_dois_zeros_e_um_nao_zero_retorna_false():
    assert triples_sum_to_zero([0, 0, 1]) is False


def test_r1_quatro_zeros_retorna_true():
    assert triples_sum_to_zero([0, 0, 0, 0]) is True


def test_r1_tripla_somando_zero_com_mais_de_uma_combinacao_retorna_true():
    assert triples_sum_to_zero([-1, -2, 3, 4, -5, 6]) is True


# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparação "== 0"
# ---------------------------------------------------------------------------

def test_r1_soma_um_acima_de_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, -2]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    assert triples_sum_to_zero([-1, -2, 2]) is False


def test_r1_soma_exatamente_zero_com_negativos_retorna_true():
    assert triples_sum_to_zero([-1, -1, 2]) is True


def test_r1_soma_exatamente_zero_com_inteiros_grandes_retorna_true():
    big = 10**12
    assert triples_sum_to_zero([big, -big, 0]) is True


def test_r1_soma_proxima_de_zero_com_inteiros_grandes_retorna_false():
    big = 10**12
    assert triples_sum_to_zero([big, -big, 1]) is False


# ---------------------------------------------------------------------------
# R1 - Comportamento com elementos repetidos e distintos
# ---------------------------------------------------------------------------

def test_r1_elementos_repetidos_usados_em_posicoes_distintas_retorna_true():
    # A função compara por posição, não por valor: [2, 2, -4] tem três posições.
    assert triples_sum_to_zero([2, 2, -4]) is True


def test_r1_apenas_dois_elementos_repetidos_nao_formam_tripla_retorna_false():
    assert triples_sum_to_zero([2, 2, 3]) is False


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada (comportamento atual com floats e outros tipos)
# ---------------------------------------------------------------------------

def test_r1_floats_que_somam_zero_retorna_true():
    assert triples_sum_to_zero([1.5, 2.5, -4.0]) is True


def test_r1_floats_que_nao_somam_zero_retorna_false():
    assert triples_sum_to_zero([1.5, 2.5, -4.1]) is False


def test_r1_tupla_com_elementos_somando_zero_retorna_true():
    # len() e indexação funcionam em tuplas; o código não exige list estrito.
    assert triples_sum_to_zero((1, 2, -3)) is True


def test_r1_lista_com_none_levanta_type_error():
    # Entrada inválida: a soma com None falha em tempo de execução.
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, None, 2])


def test_r1_lista_com_string_levanta_type_error():
    # Entrada inválida: int + str não é suportado.
    with pytest.raises(TypeError):
        triples_sum_to_zero([1, "2", -3])


def test_r1_none_como_entrada_levanta_type_error():
    # len(None) não é válido.
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


# ---------------------------------------------------------------------------
# R1 - Curto-circuito: a função retorna assim que encontra a primeira tripla
# ---------------------------------------------------------------------------

def test_r1_retorna_assim_que_encontra_primeira_tripla_sem_avaliar_restante():
    # Após a tripla (1, 2, -3) ser encontrada, o elemento None no fim não é somado.
    assert triples_sum_to_zero([1, 2, -3, None]) is True
