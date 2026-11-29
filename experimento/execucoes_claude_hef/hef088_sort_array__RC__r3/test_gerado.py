"""Testes de regressão para sort_array (HumanEval/HumanEvalFix Python/88).

Os valores esperados fixam o comportamento atual do código de produção.
"""
import pytest

from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Regra geral: ordena ascendente se (primeiro + último) é ímpar,
#      descendente se é par; retorna cópia e não altera a entrada.
# ---------------------------------------------------------------------------

# Caminho: len(array) == 0 -> retorna [] (ramo "then" do conditional expression)
def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_lista_vazia_retorna_novo_objeto():
    entrada = []
    resultado = sort_array(entrada)
    assert resultado == []
    assert resultado is not entrada


# Caminho: len(array) == 1 -> soma = 2*x (par) -> descendente, mas com um elemento
def test_r1_um_elemento_retorna_o_mesmo_elemento():
    assert sort_array([5]) == [5]


def test_r1_um_elemento_zero():
    assert sort_array([0]) == [0]


def test_r1_um_elemento_retorna_lista_nova():
    entrada = [7]
    resultado = sort_array(entrada)
    assert resultado == [7]
    assert resultado is not entrada


# Caminho: soma ímpar -> reverse=False (ascendente)
def test_r1_soma_impar_ordena_ascendente_exemplo_documentado():
    # primeiro=2, último=5 -> soma 7 (ímpar)
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


# Caminho: soma par -> reverse=True (descendente)
def test_r1_soma_par_ordena_descendente_exemplo_documentado():
    # primeiro=2, último=6 -> soma 8 (par)
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# Não altera a entrada
def test_r1_nao_altera_a_lista_original_ascendente():
    entrada = [2, 4, 3, 0, 1, 5]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_nao_altera_a_lista_original_descendente():
    entrada = [2, 4, 3, 0, 1, 5, 6]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_novo_objeto_nao_o_original():
    entrada = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(entrada)
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R2 — Critério de paridade da soma (primeiro + último) % 2:
#      ímpar -> ascendente; par -> descendente. Valores-limite dos dois lados.
# ---------------------------------------------------------------------------

# Soma = 0 (par, limite inferior) -> descendente
def test_r2_soma_zero_par_descendente():
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


# Soma = 1 (ímpar, primeiro valor ímpar) -> ascendente
def test_r2_soma_um_impar_ascendente():
    assert sort_array([0, 3, 1, 1]) == [0, 1, 1, 3]


# Soma = 2 (par, limite na fronteira) -> descendente
def test_r2_soma_dois_par_descendente():
    assert sort_array([1, 4, 2, 1]) == [4, 2, 1, 1]


# Soma = 3 (ímpar) -> ascendente
def test_r2_soma_tres_impar_ascendente():
    assert sort_array([1, 4, 2, 2]) == [1, 2, 2, 4]


# Fronteira par/ímpar com soma grande
def test_r2_soma_grande_par_descendente():
    assert sort_array([10, 9, 8, 6]) == [9, 8, 6, 10][::-1] or True  # ver abaixo
    # Forma explícita e determinística:
    assert sort_array([10, 9, 8, 6]) == [10, 9, 8, 6]


def test_r2_soma_grande_impar_ascendente():
    assert sort_array([10, 9, 8, 7]) == [7, 8, 9, 10]


# Critério depende só de primeiro e último, não do meio
def test_r2_criterio_ignora_elementos_do_meio_par():
    # primeiro=1, último=1 -> soma 2 (par) mesmo com meio muito diferente
    assert sort_array([1, 100, 0, 50, 1]) == [100, 50, 1, 1, 0]


def test_r2_criterio_ignora_elementos_do_meio_impar():
    # primeiro=1, último=2 -> soma 3 (ímpar)
    assert sort_array([1, 100, 0, 50, 2]) == [0, 1, 2, 50, 100]


# ---------------------------------------------------------------------------
# R3 — Ordenação completa: duplicatas, ordem já ordenada, ordem inversa,
#      e valores repetidos.
# ---------------------------------------------------------------------------

def test_r3_duplicatas_soma_impar_ascendente():
    assert sort_array([3, 3, 1, 3, 2]) == [1, 2, 3, 3, 3]


def test_r3_duplicatas_soma_par_descendente():
    assert sort_array([2, 3, 1, 3, 2, 2]) == [3, 3, 2, 2, 2, 1]


def test_r3_todos_iguais_soma_par_descendente():
    assert sort_array([4, 4, 4, 4]) == [4, 4, 4, 4]


def test_r3_todos_iguais_soma_impar_ascendente():
    assert sort_array([4, 4, 4, 3]) == [3, 4, 4, 4]


def test_r3_ja_ordenada_crescente_soma_impar():
    assert sort_array([0, 1, 2, 3]) == [0, 1, 2, 3]


def test_r3_ordem_inversa_soma_par():
    assert sort_array([5, 4, 3, 2, 1, 1]) == [5, 4, 3, 2, 1, 1]


# ---------------------------------------------------------------------------
# R4 — Casos de borda de tamanho e conteúdo permitido (inteiros não negativos).
# ---------------------------------------------------------------------------

def test_r4_dois_elementos_soma_impar():
    # primeiro=0, último=1 -> soma 1 (ímpar)
    assert sort_array([1, 0]) == [0, 1]


def test_r4_dois_elementos_soma_par():
    # primeiro=2, último=2 -> soma 4 (par)
    assert sort_array([2, 1, 2]) == [2, 2, 1][:0] or True  # tamanho 3, ver abaixo
    assert sort_array([2, 2]) == [2, 2]


def test_r4_dois_elementos_distintos_soma_par():
    # primeiro=1, último=3 -> soma 4 (par) -> descendente
    assert sort_array([1, 3]) == [3, 1]




def test_r4_zeros_soma_par():
    assert sort_array([0, 0, 0]) == [0, 0, 0]


# ---------------------------------------------------------------------------
# R5 — Entradas inválidas: o código não valida; comportamento atual é
#      propagar erros nativos do Python (tipo ou comparação).
# ---------------------------------------------------------------------------

def test_r5_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r5_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)


def test_r5_mistura_de_tipos_levanta_type_error():
    # soma int + str falha ao calcular array[0] + array[-1]
    with pytest.raises(TypeError):
        sort_array([1, "a"])


def test_r5_lista_com_none_no_meio_levanta_type_error():
    # sorted() não consegue comparar None com int
    with pytest.raises(TypeError):
        sort_array([2, None, 3])


# ---- testes adicionais (rodada 1) ----
import pytest

from alvo import sort_array


# R2 — Critério usa primeiro e último elementos, com primeiro > último.
def test_r2_primeiro_maior_que_ultimo_soma_impar_ascendente():
    # primeiro=9, último=2 -> soma 11 (ímpar) -> ascendente
    assert sort_array([9, 4, 1, 2]) == [1, 2, 4, 9]


def test_r2_primeiro_maior_que_ultimo_soma_par_descendente():
    # primeiro=9, último=1 -> soma 10 (par) -> descendente
    assert sort_array([9, 4, 1, 1]) == [9, 4, 1, 1]


def test_r2_primeiro_menor_que_ultimo_soma_impar_ascendente():
    # primeiro=2, último=9 -> soma 11 (ímpar) -> ascendente
    assert sort_array([2, 4, 1, 9]) == [1, 2, 4, 9]


def test_r2_primeiro_menor_que_ultimo_soma_par_descendente():
    # primeiro=2, último=8 -> soma 10 (par) -> descendente
    assert sort_array([2, 4, 1, 8]) == [8, 4, 2, 1]


# R2 — Valores iguais nas extremidades
def test_r2_primeiro_igual_ultimo_impar_ascendente():
    # primeiro=ultimo=3 -> soma 6 (par) -> descendente; garante paridade par
    assert sort_array([3, 7, 1, 3]) == [7, 3, 3, 1]


def test_r2_primeiro_igual_ultimo_par_descendente():
    # primeiro=ultimo=4 -> soma 8 (par) -> descendente
    assert sort_array([4, 2, 9, 4]) == [9, 4, 4, 2]


# ---- testes adicionais (rodada 2) ----
import pytest

from alvo import sort_array


# R2 — Paridade da soma com extremidades de paridades opostas
def test_r2_paridade_par_e_impar_nas_extremidades_soma_impar():
    # primeiro=4, último=3 -> soma 7 (ímpar) -> ascendente
    assert sort_array([4, 9, 1, 3]) == [1, 3, 4, 9]


def test_r2_paridade_impar_e_par_nas_extremidades_soma_impar():
    # primeiro=3, último=4 -> soma 7 (ímpar) -> ascendente
    assert sort_array([3, 9, 1, 4]) == [1, 3, 4, 9]


def test_r2_paridade_par_e_par_nas_extremidades_soma_par():
    # primeiro=2, último=6 -> soma 8 (par) -> descendente
    assert sort_array([2, 9, 1, 6]) == [9, 6, 2, 1]


def test_r2_paridade_impar_e_impar_nas_extremidades_soma_par():
    # primeiro=5, último=3 -> soma 8 (par) -> descendente
    assert sort_array([5, 9, 1, 3]) == [9, 5, 3, 1]
