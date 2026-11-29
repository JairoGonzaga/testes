import pytest
from alvo import add


# R1 - Soma dos elementos pares posicionados em índices ímpares
# Caminho único: sum([lst[i] for i in range(1, len(lst), 2) if lst[i] % 2 == 0])


def test_r1_exemplo_da_docstring():
    # Exemplo documentado: índice 1 = 2 (par, soma), índice 3 = 7 (ímpar, ignora)
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_unitaria_retorna_zero():
    # Não há índice ímpar: range(1, 1, 2) é vazio
    assert add([10]) == 0


def test_r1_dois_elementos_par_no_indice_impar_soma():
    # Índice 1 par -> soma
    assert add([1, 4]) == 4


def test_r1_dois_elementos_impar_no_indice_impar_retorna_zero():
    # Índice 1 ímpar -> ignorado
    assert add([1, 5]) == 0


def test_r1_apenas_indices_pares_nao_contam():
    # Elementos pares em índices pares (0, 2, 4) são ignorados
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_todos_indices_impares_pares_somados():
    # Índices 1, 3, 5 com valores pares
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_r1_todos_indices_impares_impares_retorna_zero():
    assert add([0, 1, 0, 3, 0, 5]) == 0


def test_r1_zero_no_indice_impar_e_par_contribui_zero():
    # 0 é par; soma não se altera
    assert add([7, 0, 9, 0]) == 0


def test_r1_negativos_pares_no_indice_impar_somados():
    # -2 % 2 == 0 em Python -> considerado par
    assert add([1, -2, 3, -4]) == -6


def test_r1_negativos_impares_no_indice_impar_ignorados():
    # -3 % 2 == 1 -> ignorado
    assert add([1, -3, 3, -5]) == 0


def test_r1_mistura_pares_e_impares_em_indices_impares():
    # Índices ímpares: 1->2 (par), 3->3 (ímpar), 5->8 (par)
    assert add([9, 2, 9, 3, 9, 8]) == 10


def test_r1_lista_vazia_retorna_zero():
    # Entrada fora da especificação (non-empty), mas o código devolve 0
    assert add([]) == 0


def test_r1_valores_grandes_no_indice_impar():
    assert add([0, 10**9, 0, 2 * 10**9]) == 3 * 10**9


def test_r1_tamanho_par_ultimo_indice_impar_incluido():
    # Lista com 4 elementos: índices ímpares 1 e 3 são ambos considerados
    assert add([0, 2, 0, 4]) == 6


def test_r1_tamanho_impar_ultimo_indice_par_nao_incluido():
    # Lista com 5 elementos: último índice é 4 (par), não entra
    assert add([0, 2, 0, 4, 6]) == 6


def test_r1_nao_modifica_lista_original():
    lst = [4, 2, 6, 7]
    add(lst)
    assert lst == [4, 2, 6, 7]


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([4, 2, 6, 7], 2),
        ([10], 0),
        ([1, 4], 4),
        ([1, 5], 0),
        ([2, 1, 4, 3, 6], 0),
        ([0, 2, 0, 4, 0, 6], 12),
        ([0, 1, 0, 3, 0, 5], 0),
        ([1, -2, 3, -4], -6),
        ([9, 2, 9, 3, 9, 8], 10),
    ],
)
def test_r1_parametrizado_casos_fixados(entrada, esperado):
    assert add(entrada) == esperado
