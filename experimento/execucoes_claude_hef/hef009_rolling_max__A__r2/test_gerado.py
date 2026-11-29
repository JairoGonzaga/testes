import pytest
from alvo import rolling_max


# R1 — Para cada posição, o resultado é o máximo acumulado de todos os
# elementos vistos até aquele momento da sequência.

def test_r1_exemplo_da_docstring():
    # Verifica o exemplo fornecido na especificação.
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_crescente_mantem_cada_elemento():
    # Cada novo elemento é o novo máximo acumulado.
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_lista_decrescente_mantem_primeiro_elemento():
    # O máximo acumulado nunca diminui; permanece o primeiro (maior) valor.
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_lista_constante():
    # Todos os elementos iguais produzem o mesmo valor em todas as posições.
    assert rolling_max([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_r1_valor_maximo_aparece_no_meio():
    # Um pico no meio define o máximo acumulado a partir dele.
    assert rolling_max([1, 9, 2, 3]) == [1, 9, 9, 9]


def test_r1_negativos_com_maximo_acumulado():
    # Valores negativos também seguem a regra do máximo acumulado.
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_mistura_de_positivos_e_negativos():
    assert rolling_max([-1, 0, -2, 3, -4]) == [-1, 0, 0, 3, 3]


def test_r1_elemento_unico():
    # Fronteira: lista com um único elemento retorna esse próprio elemento.
    assert rolling_max([42]) == [42]


def test_r1_lista_vazia():
    # Fronteira: sem elementos, não há máximos a acumular.
    assert rolling_max([]) == []


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    # Cada posição da entrada gera exatamente um valor na saída.
    numbers = [3, 1, 4, 1, 5, 9, 2, 6]
    assert len(rolling_max(numbers)) == len(numbers)


def test_r1_resultado_nao_decresce():
    # O máximo acumulado é monotonicamente não decrescente.
    result = rolling_max([2, 8, 1, 7, 3, 9, 0])
    assert all(result[i] <= result[i + 1] for i in range(len(result) - 1))


def test_r1_ultimo_valor_é_maximo_global():
    # Na última posição, o máximo acumulado é o máximo de toda a lista.
    numbers = [4, -2, 10, 3, 7]
    assert rolling_max(numbers)[-1] == max(numbers)


def test_r1_entrada_nao_e_modificada():
    # A função deve gerar uma nova lista sem alterar a entrada.
    numbers = [1, 2, 3, 2]
    original = list(numbers)
    rolling_max(numbers)
    assert numbers == original
