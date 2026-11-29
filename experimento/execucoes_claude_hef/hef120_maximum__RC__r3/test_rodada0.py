import pytest
from alvo import maximum


# ---------------------------------------------------------------------------
# R1 — Retorna uma lista ordenada de tamanho k com os k maiores números de arr
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    # Exemplo 1 da especificação
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_elementos_repetidos():
    # Exemplo 2 da especificação (valores repetidos)
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    # Exemplo 3 da especificação
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_ordenado_crescente():
    # Saída deve estar em ordem crescente, independente da ordem da entrada
    resultado = maximum([10, 1, 7, 3, 9], 3)
    assert resultado == [7, 9, 10]
    assert resultado == sorted(resultado)


def test_r1_retorna_os_k_maiores_em_entrada_desordenada():
    assert maximum([5, -1, 8, 2, 0, 6], 4) == [2, 5, 6, 8]


def test_r1_tamanho_do_resultado_igual_a_k():
    resultado = maximum([1, 2, 3, 4, 5, 6], 4)
    assert len(resultado) == 4


def test_r1_valores_negativos_apenas():
    assert maximum([-10, -20, -5, -1], 2) == [-5, -1]


# ---------------------------------------------------------------------------
# R2 — k == 0 retorna lista vazia (ramo `if k == 0`)
# ---------------------------------------------------------------------------

def test_r2_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r2_k_zero_com_lista_com_um_elemento():
    assert maximum([7], 0) == []


def test_r2_k_zero_com_lista_com_negativos():
    assert maximum([-1, -2, -3], 0) == []


def test_r2_k_um_nao_cai_no_ramo_de_lista_vazia():
    # Limite logo acima de k == 0: não deve retornar []
    assert maximum([1, 2, 3], 1) == [3]


# ---------------------------------------------------------------------------
# R3 — Valores-limite de k (0 <= k <= len(arr))
# ---------------------------------------------------------------------------

def test_r3_k_igual_ao_tamanho_da_lista_retorna_lista_ordenada_inteira():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_r3_k_igual_a_um_elemento_unico():
    assert maximum([42], 1) == [42]


def test_r3_k_um_com_lista_de_tamanho_dois():
    assert maximum([9, 4], 1) == [9]


def test_r3_k_menos_um_que_tamanho_da_lista():
    assert maximum([5, 1, 4, 2], 3) == [2, 4, 5]


# ---------------------------------------------------------------------------
# R4 — Limites dos valores dos elementos ([-1000, 1000])
# ---------------------------------------------------------------------------

def test_r4_valor_minimo_permitido():
    assert maximum([-1000, 0, 1000], 1) == [1000]
    assert maximum([-1000, -999], 1) == [-999]


def test_r4_valor_maximo_permitido():
    assert maximum([1000, -1000, 999], 2) == [999, 1000]


def test_r4_todos_os_extremos():
    assert maximum([-1000, 1000, -1000, 1000], 2) == [1000, 1000]


# ---------------------------------------------------------------------------
# R5 — Limites do tamanho da lista ([1, 1000])
# ---------------------------------------------------------------------------

def test_r5_lista_de_tamanho_minimo_um_elemento():
    assert maximum([5], 1) == [5]


def test_r5_lista_de_tamanho_maximo_1000_elementos():
    arr = list(range(1000))
    resultado = maximum(arr, 3)
    assert resultado == [997, 998, 999]
    assert len(resultado) == 3


# ---------------------------------------------------------------------------
# R6 — Comportamento com efeito colateral: a função ORDENA `arr` in-place
# (o código atual chama arr.sort(); fixamos esse comportamento)
# ---------------------------------------------------------------------------

def test_r6_entrada_e_mutada_por_sort_in_place():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]


def test_r6_retorno_e_fatia_da_lista_ordenada():
    arr = [9, 7, 8]
    resultado = maximum(arr, 2)
    assert resultado == [8, 9]
    assert arr == [7, 8, 9]


# ---------------------------------------------------------------------------
# R7 — Entradas inválidas / casos de borda não tratados explicitamente
# (o código atual não valida; fixamos o comportamento observado)
# ---------------------------------------------------------------------------

def test_r7_k_maior_que_tamanho_retorna_lista_inteira_ordenada():
    # Fatia com arr[-k:] devolve a lista inteira quando k > len(arr)
    assert maximum([2, 1], 5) == [1, 2]


def test_r7_lista_vazia_com_k_zero_retorna_lista_vazia():
    assert maximum([], 0) == []


def test_r7_lista_vazia_com_k_positivo_retorna_lista_vazia():
    # arr[-k:] em lista vazia resulta em []
    assert maximum([], 2) == []




def test_r7_k_zero_nao_e_convertido_em_fatia_completa():
    # Garante que k == 0 é tratado pelo ramo específico e não por arr[-0:]
    assert maximum([5, 6, 7], 0) == []
