"""Testes de regressão para pairs_sum_to_zero.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado para uma dessas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Retorna True se existirem dois elementos DISTINTOS (por posição) cuja
#      soma é zero; False caso contrário.
# ---------------------------------------------------------------------------

# R1 — exemplos da docstring
@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([1, 3, 5, 0], False),
        ([1, 3, -2, 1], False),
        ([1, 2, 3, 7], False),
        ([2, 4, -5, 3, 5, 7], True),
        ([1], False),
    ],
)
def test_r1_exemplos_da_docstring(entrada, esperado):
    assert pairs_sum_to_zero(entrada) is esperado


# R1 — retorno é exatamente o booleano True/False
def test_r1_retorno_e_bool_true():
    assert pairs_sum_to_zero([1, -1]) is True


def test_r1_retorno_e_bool_false():
    assert pairs_sum_to_zero([1, 2]) is False


# R1 — o par deve ser de elementos distintos (posições diferentes):
#      o próprio 0 somado a si mesmo não conta
def test_r1_zero_isolado_nao_forma_par_consigo_mesmo():
    assert pairs_sum_to_zero([0]) is False


def test_r1_dois_zeros_formam_par_valido():
    # Elementos distintos (posições 0 e 1), soma 0
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_com_outro_elemento_nao_zero():
    assert pairs_sum_to_zero([0, 5]) is False


def test_r1_mesmo_valor_nao_zero_nao_forma_par_consigo_mesmo():
    # 3 + 3 != 0, e não existe par distinto que some zero
    assert pairs_sum_to_zero([3]) is False


def test_r1_valor_repetido_com_oposto_presente():
    assert pairs_sum_to_zero([4, 4, -4]) is True


# R1 — par encontrado em qualquer posição (início, meio, fim)
def test_r1_par_nas_primeiras_posicoes():
    assert pairs_sum_to_zero([5, -5, 1, 2]) is True


def test_r1_par_nas_ultimas_posicoes():
    assert pairs_sum_to_zero([1, 2, 3, -3]) is True


def test_r1_par_no_meio():
    assert pairs_sum_to_zero([1, 7, -7, 9]) is True


# R1 — ordem do par não importa (o negativo pode vir antes ou depois)
def test_r1_negativo_antes_do_positivo():
    assert pairs_sum_to_zero([-8, 8]) is True


def test_r1_positivo_antes_do_negativo():
    assert pairs_sum_to_zero([8, -8]) is True


# R1 — números negativos sem par oposto
def test_r1_somente_negativos_sem_par():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_somente_positivos_sem_par():
    assert pairs_sum_to_zero([1, 2, 3]) is False


# R1 — valores grandes
def test_r1_valores_grandes_com_par():
    assert pairs_sum_to_zero([10**12, -(10**12)]) is True


def test_r1_valores_grandes_sem_par():
    assert pairs_sum_to_zero([10**12, -(10**12) + 1]) is False


# R1 — soma próxima de zero, mas não zero (valores-limite de ±1)
def test_r1_soma_um_nao_e_zero():
    assert pairs_sum_to_zero([1, 1]) is False


def test_r1_soma_menos_um_nao_e_zero():
    assert pairs_sum_to_zero([-1, -1]) is False


def test_r1_quase_par_com_diferenca_de_um():
    assert pairs_sum_to_zero([2, -3]) is False


# R1 — entrada vazia: nenhum par possível
def test_r1_lista_vazia():
    assert pairs_sum_to_zero([]) is False


# R1 — lista de dois elementos: limite inferior de tamanho para um par
def test_r1_dois_elementos_com_par():
    assert pairs_sum_to_zero([2, -2]) is True


def test_r1_dois_elementos_sem_par():
    assert pairs_sum_to_zero([2, 3]) is False


# R1 — o primeiro par encontrado já encerra a busca (retorno antecipado)
def test_r1_retorno_antecipado_com_multiplos_pares():
    assert pairs_sum_to_zero([1, -1, 2, -2]) is True


# R1 — múltiplos zeros, ainda formando par distinto
def test_r1_muitos_zeros():
    assert pairs_sum_to_zero([0, 0, 0, 0]) is True


# R1 — mistura de zero com pares opostos
def test_r1_zero_com_par_oposto_presente():
    assert pairs_sum_to_zero([0, 1, -1]) is True


# R1 — entradas inválidas: o código não valida tipos, então a comparação
#      com 0 deve levantar exceção ao receber elementos não numéricos
def test_r1_entrada_nao_lista_levanta_erro():
    # Um inteiro não é iterável: o enumerate levanta TypeError
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)


def test_r1_none_levanta_erro():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


def test_r1_elementos_nao_numericos_levantam_erro():
    # "a" + "b" é concatenação de strings (não é 0), mas "a" + 1 levanta TypeError
    with pytest.raises(TypeError):
        pairs_sum_to_zero(["a", 1])


def test_r1_strings_iguais_nao_levantam_erro_e_retornam_false():
    # "a" + "a" é "aa" (str), que nunca é igual a 0 -> False, sem exceção
    assert pairs_sum_to_zero(["a", "a"]) is False


def test_r1_float_com_soma_zero():
    assert pairs_sum_to_zero([1.5, -1.5]) is True


def test_r1_float_sem_soma_zero():
    assert pairs_sum_to_zero([1.5, 1.5]) is False
