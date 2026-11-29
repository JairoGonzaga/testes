import pytest
from alvo import rolling_max


# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência.


def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert rolling_max([]) == []


def test_r1_um_unico_elemento_retorna_o_proprio_elemento():
    assert rolling_max([7]) == [7]


def test_r1_um_unico_elemento_zero():
    assert rolling_max([0]) == [0]


def test_r1_um_unico_elemento_negativo():
    assert rolling_max([-5]) == [-5]


def test_r1_sequencia_crescente():
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_sequencia_constante():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_primeiro_elemento_e_o_maximo_global():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_ultimo_elemento_e_o_maximo_global():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]


def test_r1_maximo_no_meio_da_sequencia():
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_r1_valores_negativos():
    assert rolling_max([-3, -1, -4, -2]) == [-3, -1, -1, -1]


def test_r1_todos_negativos_com_maximo_no_final():
    assert rolling_max([-10, -20, -5]) == [-10, -10, -5]


def test_r1_mistura_negativos_e_positivos():
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_r1_zeros_e_positivos():
    assert rolling_max([0, 0, 1, 0]) == [0, 0, 1, 1]


def test_r1_igualdade_nao_altera_maximo():
    assert rolling_max([2, 2, 1, 2]) == [2, 2, 2, 2]


def test_r1_valores_iguais_ao_limite_entre_maximos():
    assert rolling_max([5, 6, 5, 6, 7]) == [5, 6, 6, 6, 7]


def test_r1_comprimento_da_saida_igual_entrada():
    entrada = [4, 1, 7, 2, 9, 3]
    assert len(rolling_max(entrada)) == len(entrada)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = rolling_max(entrada)
    assert resultado is not entrada


def test_r1_retorna_lista_do_tipo_list():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_inteiros_grandes():
    assert rolling_max([10**12, 10**9, 10**15]) == [10**12, 10**12, 10**15]


def test_r1_saida_nunca_decresce():
    entrada = [3, -2, 8, 1, 8, -7, 10]
    resultado = rolling_max(entrada)
    assert all(resultado[i] <= resultado[i + 1] for i in range(len(resultado) - 1))


def test_r1_cada_posicao_e_maximo_do_prefixo():
    entrada = [4, 2, 6, 1, 9, 3]
    esperado = [max(entrada[: i + 1]) for i in range(len(entrada))]
    assert rolling_max(entrada) == esperado


# Entradas inválidas: o código atual não valida tipos. Fixamos o comportamento
# observado: None como elemento inicial faz com que o primeiro elemento seja
# tratado como ausente, portanto o valor None não é propagado como máximo.


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_elemento_none_no_meio_e_ignorado_como_sentinela():
    # running_max None é sentinela: se o primeiro elemento for None, o próximo
    # passa a ser o novo running_max sem comparação.
    assert rolling_max([None, 2, 1]) == [None, 2, 2]


def test_r1_elementos_nao_comparaveis_levantam_erro():
    with pytest.raises(TypeError):
        rolling_max([1, "a"])
