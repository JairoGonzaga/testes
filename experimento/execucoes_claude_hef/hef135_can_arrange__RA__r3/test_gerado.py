import pytest
from alvo import can_arrange


# R1 — Retorna o maior índice i tal que arr[i] < arr[i-1]; caso contrário, -1.


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_retorna_3():
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_r1_exemplo_docstring_sem_descida_retorna_menos_1():
    assert can_arrange([1, 2, 3]) == -1


# --- Entradas degeneradas (laço não executa) ---

def test_r1_lista_vazia_retorna_menos_1():
    assert can_arrange([]) == -1


def test_r1_um_elemento_retorna_menos_1():
    assert can_arrange([7]) == -1


def test_r1_dois_elementos_crescentes_retorna_menos_1():
    assert can_arrange([1, 2]) == -1


def test_r1_dois_elementos_decrescentes_retorna_1():
    assert can_arrange([2, 1]) == 1


# --- Caminho em que a condição arr[i] < arr[i-1] nunca é verdadeira ---

def test_r1_estritamente_crescente_longa_retorna_menos_1():
    assert can_arrange([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == -1


def test_r1_negativos_crescentes_retorna_menos_1():
    assert can_arrange([-5, -3, -1, 0, 2]) == -1


# --- Caminho em que a condição é verdadeira ---

def test_r1_descida_no_inicio_retorna_indice_1():
    assert can_arrange([3, 1, 2, 4]) == 1


def test_r1_descida_no_fim_retorna_ultimo_indice():
    assert can_arrange([1, 2, 3, 0]) == 3


def test_r1_unica_descida_no_meio():
    assert can_arrange([1, 3, 2, 4, 5]) == 2


def test_r1_varias_descidas_retorna_maior_indice():
    # descidas em i=1 (3<5? não) — índices com arr[i] < arr[i-1]: 2 (2<4? não)...
    # Conta-se a última ocorrência: [5,4,3,2,1] -> descidas em 1,2,3,4 -> 4
    assert can_arrange([5, 4, 3, 2, 1]) == 4


def test_r1_multiplas_descidas_intercaladas_retorna_ultima():
    # descidas em i=1 (1<3), i=3 (2<4), i=5 (0<6) -> último = 5
    assert can_arrange([3, 1, 4, 2, 6, 0]) == 5


def test_r1_descida_em_indice_2_com_negativos():
    assert can_arrange([-10, -5, -7, 0]) == 2


# --- Valores-limite da comparação (estritamente menor) ---

def test_r1_diferenca_minima_de_um_gera_descida():
    assert can_arrange([2, 1, 3]) == 1


def test_r1_diferenca_minima_crescente_nao_gera_descida():
    assert can_arrange([1, 2, 3]) == -1


def test_r1_valores_iguais_nao_sao_descida():
    # Embora a especificação exclua duplicatas, fixa-se o comportamento atual:
    # arr[i] == arr[i-1] não satisfaz '<', logo não conta como descida.
    assert can_arrange([1, 1, 2]) == -1


def test_r1_igualdade_seguida_de_descida():
    # Índice 1 é igual (não conta); índice 3 é descida.
    assert can_arrange([1, 1, 2, 1]) == 3


def test_r1_igualdade_nao_substitui_descida_anterior():
    # Descida em i=1 (0<2); i=2 igual (não conta) -> resultado 1
    assert can_arrange([2, 0, 0]) == 1


# --- Entradas de tipos/valores extremos ---

def test_r1_valores_grandes():
    assert can_arrange([10**9, 10**9 + 1, 10**9 - 1]) == 2


def test_r1_floats_com_descida():
    assert can_arrange([1.0, 2.5, 2.4, 3.0]) == 2


def test_r1_floats_sem_descida():
    assert can_arrange([0.1, 0.2, 0.3]) == -1


def test_r1_tupla_de_entrada_funciona_como_sequencia():
    assert can_arrange((1, 2, 4, 3, 5)) == 3


def test_r1_string_como_sequencia_comparavel():
    # Strings são sequências indexáveis; comparação lexicográfica de caracteres
    assert can_arrange("abcba") == 4


@pytest.mark.parametrize(
    "arr, esperado",
    [
        ([1, 2, 4, 3, 5], 3),
        ([1, 2, 3], -1),
        ([], -1),
        ([9], -1),
        ([9, 8], 1),
        ([1, 2, 3, 2, 1], 4),
        ([0, -1, -2], 2),
    ],
)
def test_r1_parametrizado_casos_mistos(arr, esperado):
    assert can_arrange(arr) == esperado
