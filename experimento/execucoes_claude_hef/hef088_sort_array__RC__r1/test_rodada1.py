import pytest
from alvo import sort_array


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


def test_r1_exemplo_elemento_unico_retorna_o_proprio_elemento():
    assert sort_array([5]) == [5]


def test_r1_exemplo_soma_impar_ordena_crescente():
    # primeiro (2) + último (5) = 7 -> ímpar -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_exemplo_soma_par_ordena_decrescente():
    # primeiro (2) + último (6) = 8 -> par -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


# ---------------------------------------------------------------------------
# R1 — Caminho `if len(array) == 0` (ramo vazio vs. não vazio)
# ---------------------------------------------------------------------------

def test_r1_ramo_vazio_nao_acessa_indices():
    # Lista vazia não pode indexar array[0]; deve retornar [] sem erro
    assert sort_array([]) == []


def test_r1_ramo_nao_vazio_com_dois_elementos():
    # len == 2 é o menor caso não vazio e acessa array[0] e array[-1]
    assert sort_array([1, 2]) == [1, 2]  # soma 3 ímpar -> crescente


def test_r1_retorno_vazio_e_nova_lista():
    entrada = []
    resultado = sort_array(entrada)
    assert resultado == []
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Expressão `(array[0] + array[-1]) % 2 == 0` (paridade da soma)
# ---------------------------------------------------------------------------

def test_r1_soma_par_com_zeros_descendente():
    # 0 + 0 = 0 -> par -> decrescente
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_r1_soma_impar_no_limite_1_ordena_crescente():
    # 0 + 1 = 1 -> ímpar -> crescente (limite inferior da soma ímpar)
    assert sort_array([0, 5, 2, 1]) == [0, 1, 2, 5]


def test_r1_soma_par_no_limite_2_ordena_decrescente():
    # 1 + 1 = 2 -> par -> decrescente (primeiro valor ímpar pequeno)
    assert sort_array([1, 5, 2, 1]) == [5, 2, 1, 1]


def test_r1_soma_par_de_valores_pares_descendente():
    # 2 + 4 = 6 -> par -> decrescente
    assert sort_array([2, 9, 1, 4]) == [9, 4, 2, 1]


def test_r1_soma_impar_de_valores_pares_e_impares_crescente():
    # 2 + 3 = 5 -> ímpar -> crescente
    assert sort_array([2, 9, 1, 3]) == [1, 2, 3, 9]


def test_r1_soma_par_grande_descendente():
    # 100 + 200 = 300 -> par -> decrescente
    assert sort_array([100, 7, 50, 200]) == [200, 100, 50, 7]


def test_r1_soma_impar_grande_crescente():
    # 100 + 201 = 301 -> ímpar -> crescente
    assert sort_array([100, 7, 50, 201]) == [7, 50, 100, 201]


# ---------------------------------------------------------------------------
# R1 — Elemento único: primeiro == último (soma é o dobro do valor)
# ---------------------------------------------------------------------------

def test_r1_elemento_unico_zero():
    # 0 + 0 = 0 -> par -> decrescente (trivial, mas fixa o retorno)
    assert sort_array([0]) == [0]


def test_r1_elemento_unico_impar():
    # 3 + 3 = 6 -> par -> decrescente (trivial, mas fixa o retorno)
    assert sort_array([3]) == [3]


# ---------------------------------------------------------------------------
# R1 — Laço/ordenação: duplicatas, ordem já ordenada, ordem inversa
# ---------------------------------------------------------------------------

def test_r1_duplicatas_soma_impar_crescente():
    # 1 + 2 = 3 -> ímpar -> crescente
    assert sort_array([1, 3, 3, 2, 1, 2]) == [1, 1, 2, 2, 3, 3]


def test_r1_duplicatas_soma_par_decrescente():
    # 2 + 2 = 4 -> par -> decrescente
    assert sort_array([2, 3, 3, 1, 2]) == [3, 3, 2, 2, 1]


def test_r1_ja_ordenada_crescente_soma_impar():
    assert sort_array([0, 1, 2, 3]) == [0, 1, 2, 3]


def test_r1_ja_ordenada_decrescente_soma_par():
    # 4 + 4 = 8 -> par -> decrescente
    assert sort_array([4, 3, 2, 4]) == [4, 4, 3, 2]


def test_r1_ordem_inversa_soma_impar():
    # 9 + 0 = 9 -> ímpar -> crescente
    assert sort_array([9, 7, 5, 3, 1, 0]) == [0, 1, 3, 5, 7, 9]


def test_r1_todos_iguais_soma_par():
    # 2 + 2 = 4 -> par -> decrescente
    assert sort_array([2, 2, 2, 2]) == [2, 2, 2, 2]


def test_r1_todos_iguais_soma_impar():
    # 1 + 1 = 2 -> par -> decrescente (mantém iguais)
    assert sort_array([1, 1, 1]) == [1, 1, 1]


# ---------------------------------------------------------------------------
# R1 — Não altera o array original (nota da especificação)
# ---------------------------------------------------------------------------

def test_r1_nao_altera_array_original_soma_impar():
    entrada = [2, 4, 3, 0, 1, 5]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_nao_altera_array_original_soma_par():
    entrada = [2, 4, 3, 0, 1, 5, 6]
    copia = list(entrada)
    sort_array(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_nao_mesma_referencia():
    entrada = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(entrada)
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não tratados pela especificação
# (fixa o comportamento atual: a implementação não valida entrada)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(5)


def test_r1_lista_com_negativos_soma_impar_crescente():
    # -1 + 2 = 1 -> ímpar -> crescente (fixa comportamento com negativos)
    assert sort_array([-1, 3, 0, 2]) == [-1, 0, 2, 3]


def test_r1_lista_com_negativos_soma_par_decrescente():
    # -2 + 2 = 0 -> par -> decrescente
    assert sort_array([-2, 5, 1, 2]) == [5, 2, 1, -2]


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import sort_array


def test_r1_fronteira_paridade_extremos_ambos_impares_soma_par_decrescente():
    # 1 + 3 = 4 (par) e 1 - 3 = -2 (par): decrescente
    assert sort_array([1, 9, 4, 3]) == [9, 4, 3, 1]


def test_r1_fronteira_paridade_extremos_par_impar_soma_impar_crescente():
    # 2 + 3 = 5 (ímpar) e 2 - 3 = -1 (ímpar): crescente
    assert sort_array([2, 9, 4, 3]) == [2, 3, 4, 9]


def test_r1_paridade_grande_valor_soma_par_decrescente():
    # 1000 + 2000 = 3000 (par): decrescente
    assert sort_array([1000, 5, 2000]) == [2000, 1000, 5]


def test_r1_paridade_grande_valor_soma_impar_crescente():
    # 1000 + 2001 = 3001 (ímpar): crescente
    assert sort_array([1000, 5, 2001]) == [5, 1000, 2001]


def test_r1_paridade_extremos_iguais_grandes_decrescente():
    # 999 + 999 = 1998 (par): decrescente
    assert sort_array([999, 1, 999]) == [999, 999, 1]
