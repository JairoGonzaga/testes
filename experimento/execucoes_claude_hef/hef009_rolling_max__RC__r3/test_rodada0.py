import pytest
from alvo import rolling_max


# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência.


def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert rolling_max([]) == []


def test_r1_um_unico_elemento_retorna_ele_mesmo():
    assert rolling_max([5]) == [5]


def test_r1_um_unico_elemento_zero():
    assert rolling_max([0]) == [0]


def test_r1_um_unico_elemento_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_todos_elementos_iguais():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_primeiro_elemento_e_o_maximo_global():
    assert rolling_max([10, 1, 2, 9, 3]) == [10, 10, 10, 10, 10]


def test_r1_ultimo_elemento_e_novo_maximo():
    assert rolling_max([1, 2, 3, 4, 100]) == [1, 2, 3, 4, 100]


def test_r1_maximo_no_meio_da_sequencia():
    assert rolling_max([1, 5, 2, 3]) == [1, 5, 5, 5]


def test_r1_valores_negativos_comparacao_correta():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_mistura_negativos_e_positivos():
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_r1_zero_como_maximo_inicial_com_negativos_depois():
    assert rolling_max([0, -1, -2]) == [0, 0, 0]


def test_r1_negativo_inicial_seguido_de_zero():
    assert rolling_max([-1, 0]) == [-1, 0]


def test_r1_limite_menos_um_e_zero_comparacao_de_fronteira():
    assert rolling_max([0, -1, 0, 1, 0]) == [0, 0, 0, 1, 1]


def test_r1_valores_grandes():
    assert rolling_max([10**9, 10**12, 10**6]) == [10**9, 10**12, 10**12]


def test_r1_valores_muito_negativos():
    assert rolling_max([-10**12, -10**9, -10**15]) == [-10**12, -10**9, -10**9]


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [4, 1, 7, 2, 9, 0]
    assert len(rolling_max(entrada)) == len(entrada)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_a_entrada():
    entrada = [1, 2, 3]
    resultado = rolling_max(entrada)
    assert resultado is not entrada


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_resultado_nao_decresce():
    resultado = rolling_max([3, 1, 4, 1, 5, 9, 2, 6])
    assert all(resultado[i] <= resultado[i + 1] for i in range(len(resultado) - 1))


def test_r1_resultado_consistente_em_chamadas_repetidas():
    entrada = [2, 8, 1, 9]
    assert rolling_max(entrada) == rolling_max(entrada)


def test_r1_sequencia_longa_com_padrao_repetido():
    entrada = [1, 3, 2] * 4
    assert rolling_max(entrada) == [1, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]


# Entradas inválidas: o código atual não faz validação explícita.
# Os testes abaixo fixam o comportamento observado (TypeError ao
# operar com tipos não comparáveis ou não iteráveis).


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        rolling_max(42)


def test_r1_elementos_nao_comparaveis_levantam_type_error():
    with pytest.raises(TypeError):
        rolling_max([1, "2", 3])
