import pytest
from alvo import rolling_max


# ---------------------------------------------------------------------------
# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: laço não executa, retorna []
    assert rolling_max([]) == []


def test_r1_elemento_unico_retorna_o_proprio_elemento():
    # Caminho: running_max is None na primeira iteração
    assert rolling_max([5]) == [5]


def test_r1_elemento_unico_zero():
    assert rolling_max([0]) == [0]


def test_r1_elemento_unico_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    # Caminho: max(running_max, n) sempre devolve n
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    # Caminho: max(running_max, n) sempre devolve running_max
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_sequencia_constante():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_maximo_no_inicio_seguido_de_valores_menores():
    assert rolling_max([9, 1, 2, 3]) == [9, 9, 9, 9]


def test_r1_maximo_no_fim_atualiza_somente_no_fim():
    assert rolling_max([1, 2, 3, 9]) == [1, 2, 3, 9]


def test_r1_valor_igual_ao_maximo_corrente_nao_altera_resultado():
    # Limite da comparação: n == running_max
    assert rolling_max([2, 2, 1, 2, 3, 3]) == [2, 2, 2, 2, 3, 3]


def test_r1_valor_imediatamente_maior_que_maximo_corrente():
    # Limite da comparação: n == running_max + 1
    assert rolling_max([4, 5]) == [4, 5]


def test_r1_valor_imediatamente_menor_que_maximo_corrente():
    # Limite da comparação: n == running_max - 1
    assert rolling_max([5, 4]) == [5, 5]


def test_r1_negativos_somente():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_misturando_negativos_e_positivos():
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_r1_zeros_e_negativos():
    assert rolling_max([0, -1, 0, -2]) == [0, 0, 0, 0]


def test_r1_inteiros_grandes():
    grande = 10**18
    assert rolling_max([1, grande, 2, grande + 1]) == [1, grande, grande, grande + 1]


def test_r1_inteiros_negativos_grandes():
    grande = -(10**18)
    assert rolling_max([grande, grande - 1, grande + 1]) == [grande, grande, grande + 1]


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [4, 1, 7, 2, 2, 9, 0]
    resultado = rolling_max(entrada)
    assert len(resultado) == len(entrada)
    assert resultado == [4, 4, 7, 7, 7, 9, 9]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_a_entrada():
    entrada = [1, 2, 3]
    resultado = rolling_max(entrada)
    assert resultado is not entrada


def test_r1_retorna_do_tipo_list():
    assert isinstance(rolling_max([1, 2]), list)


def test_r1_resultado_nao_decresce():
    resultado = rolling_max([3, 1, 4, 1, 5, 9, 2, 6])
    assert all(a <= b for a, b in zip(resultado, resultado[1:]))


def test_r1_ultimo_elemento_eh_maximo_global():
    entrada = [3, 1, 4, 1, 5, 9, 2, 6]
    assert rolling_max(entrada)[-1] == max(entrada)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_typeerror():
    # Código atual itera sobre None -> TypeError
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_elemento_none_na_lista_levanta_typeerror():
    # Primeiro elemento None vira running_max=None e a próxima iteração
    # reinicia o acumulador; o comportamento atual é fixado aqui com a
    # sequência [None] (sem comparação) — o código aceita None como primeiro
    # valor. Com um elemento não numérico após um numérico, max() falha.
    with pytest.raises(TypeError):
        rolling_max([1, None])


def test_r1_string_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        rolling_max([1, "2"])


def test_r1_inteiro_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        rolling_max(42)
