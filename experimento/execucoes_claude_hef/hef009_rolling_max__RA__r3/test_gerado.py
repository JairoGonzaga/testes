import pytest
from alvo import rolling_max


# ---------------------------------------------------------------------------
# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho do laço que nunca executa; running_max permanece None
    assert rolling_max([]) == []


def test_r1_elemento_unico_retorna_o_proprio_elemento():
    # Caminho do primeiro elemento (running_max is None)
    assert rolling_max([5]) == [5]


def test_r1_elemento_unico_zero():
    assert rolling_max([0]) == [0]


def test_r1_elemento_unico_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    # Ramo max(running_max, n) onde n é sempre o novo máximo
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    # Ramo max(running_max, n) onde running_max se mantém
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_sequencia_constante():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_todos_negativos():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_misto_negativos_e_positivos():
    assert rolling_max([-2, -1, 0, -3, 2, -5]) == [-2, -1, 0, 0, 2, 2]


def test_r1_zero_no_inicio_com_negativos_depois():
    assert rolling_max([0, -1, -2]) == [0, 0, 0]


def test_r1_negativo_no_inicio_seguido_de_zero():
    assert rolling_max([-1, 0]) == [-1, 0]


def test_r1_novo_maximo_apenas_no_final():
    assert rolling_max([1, 1, 1, 9]) == [1, 1, 1, 9]


def test_r1_novo_maximo_apenas_no_inicio():
    assert rolling_max([9, 1, 1, 1]) == [9, 9, 9, 9]


def test_r1_maximos_repetidos_intercalados():
    assert rolling_max([2, 5, 2, 5, 2]) == [2, 5, 5, 5, 5]


def test_r1_igualdade_nao_altera_resultado():
    # Valor igual ao máximo atual não gera mudança (limite da comparação)
    assert rolling_max([4, 4, 5, 5, 4]) == [4, 4, 5, 5, 5]


def test_r1_diferenca_de_um_acima_do_maximo():
    assert rolling_max([10, 11]) == [10, 11]


def test_r1_diferenca_de_um_abaixo_do_maximo():
    assert rolling_max([10, 9]) == [10, 10]


def test_r1_valores_grandes():
    assert rolling_max([10**12, 10**9, 10**12 + 1]) == [10**12, 10**12, 10**12 + 1]


def test_r1_valores_negativos_grandes():
    assert rolling_max([-(10**12), -(10**15), -(10**9)]) == [-(10**12), -(10**12), -(10**9)]


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [3, 1, 4, 1, 5, 9, 2, 6]
    resultado = rolling_max(entrada)
    assert len(resultado) == len(entrada)
    assert resultado == [3, 3, 4, 4, 5, 9, 9, 9]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = rolling_max(entrada)
    assert resultado is not entrada


def test_r1_retorno_é_lista():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_entrada_com_zeros_intercalados():
    assert rolling_max([0, 3, 0, 0, 7, 0]) == [0, 3, 3, 3, 7, 7]


def test_r1_pico_no_meio_e_queda():
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_r1_longa_sequencia_com_padrao_repetido():
    entrada = [1, 2, 3] * 10
    esperado = [1, 2, 3] * 0 + [1, 2, 3, 3, 3, 3, 3, 3, 3, 3] * 0
    esperado = []
    maximo = None
    for n in entrada:
        maximo = n if maximo is None else max(maximo, n)
        esperado.append(maximo)
    assert rolling_max(entrada) == esperado
    assert rolling_max(entrada)[-1] == 3


# ---------------------------------------------------------------------------
# Entradas inválidas — comportamento atual do código (não tratado explicitamente)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # Iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_elemento_nao_comparavel_levanta_type_error():
    # max() entre int e str levanta TypeError
    with pytest.raises(TypeError):
        rolling_max([1, "2"])


def test_r1_elemento_none_no_meio_levanta_type_error():
    with pytest.raises(TypeError):
        rolling_max([1, None, 2])
