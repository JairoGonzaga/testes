import pytest
from alvo import add_elements


# ---------------------------------------------------------------------------
# R1 - soma dos elementos com no maximo dois digitos entre os k primeiros
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 = 24 (111 e 4000 possuem mais de dois digitos)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_todos_os_elementos_com_dois_digitos_ou_menos():
    arr = [10, 20, 30, 40]
    assert add_elements(arr, 4) == 100


def test_r1_nenhum_elemento_com_dois_digitos_ou_menos():
    arr = [100, 200, 300, 4000]
    assert add_elements(arr, 4) == 0


def test_r1_soma_apenas_dos_k_primeiros_elementos():
    # Elementos fora da janela [:k] nao devem entrar na soma
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 2) == 3
    assert add_elements(arr, 3) == 6
    assert add_elements(arr, 5) == 15


def test_r1_elemento_fora_da_janela_com_dois_digitos_nao_entra():
    arr = [1, 2, 99]
    assert add_elements(arr, 2) == 3


# ---------------------------------------------------------------------------
# R1 - valores-limite do criterio "at most two digits" (len(str(elem)) <= 2)
# ---------------------------------------------------------------------------

def test_r1_limite_um_digito_entra():
    assert add_elements([7], 1) == 7


def test_r1_limite_dois_digitos_entra():
    assert add_elements([99], 1) == 99


def test_r1_limite_tres_digitos_fica_de_fora():
    assert add_elements([100], 1) == 0


def test_r1_limite_dois_digitos_negativos_entram():
    # str(-10) == "-10" tem len 3, portanto NAO entra pelo criterio do codigo
    assert add_elements([-10], 1) == 0


def test_r1_limite_um_digito_negativo_tem_len_dois_e_entra():
    # str(-9) == "-9" tem len 2, portanto entra
    assert add_elements([-9], 1) == -9


def test_r1_zero_entra():
    assert add_elements([0], 1) == 0


def test_r1_menos_um_digito_negativo_entra():
    assert add_elements([-1, -2, -3], 3) == -6


def test_r1_mistura_limites_de_tamanho():
    # 9 (1 digito) e 99 (2) entram; 100 (3) e 1000 (4) ficam de fora
    arr = [9, 99, 100, 1000]
    assert add_elements(arr, 4) == 108


# ---------------------------------------------------------------------------
# R2 - limites de k: 1 <= k <= len(arr)
# ---------------------------------------------------------------------------

def test_r2_k_minimo_igual_a_um():
    arr = [5, 6, 7]
    assert add_elements(arr, 1) == 5


def test_r2_k_igual_ao_tamanho_do_array():
    arr = [5, 6, 7]
    assert add_elements(arr, len(arr)) == 18


def test_r2_k_um_abaixo_do_tamanho_do_array():
    arr = [5, 6, 7]
    assert add_elements(arr, len(arr) - 1) == 11


def test_r2_k_um_acima_do_inicio_da_janela():
    arr = [5, 6, 7]
    assert add_elements(arr, 2) == 11


def test_r2_array_com_um_elemento_e_k_um():
    assert add_elements([42], 1) == 42


def test_r2_tamanho_maximo_100_com_k_maximo():
    arr = list(range(1, 101))  # 1..100
    # Entram apenas os elementos com ate dois digitos: 1..99
    expected = sum(range(1, 100))
    assert add_elements(arr, 100) == expected


def test_r2_tamanho_maximo_100_com_k_minimo():
    arr = list(range(1, 101))
    assert add_elements(arr, 1) == 1


# ---------------------------------------------------------------------------
# R2 - comportamento fora dos limites (entradas invalidas, comportamento atual)
# ---------------------------------------------------------------------------

def test_r2_k_zero_retorna_zero_por_fatiamento_vazio():
    # arr[:0] e vazio -> soma vazia = 0 (comportamento atual, sem excecao)
    assert add_elements([1, 2, 3], 0) == 0


def test_r2_k_negativo_fatia_a_partir_do_fim():
    # arr[:-1] remove o ultimo elemento: [1, 2] -> 3
    assert add_elements([1, 2, 3], -1) == 3


def test_r2_k_maior_que_tamanho_usa_array_inteiro():
    # arr[:k] com k > len(arr) equivale a arr inteiro
    arr = [1, 2, 3]
    assert add_elements(arr, 10) == 6


def test_r2_array_vazio_retorna_zero():
    # Entrada fora da regra (a docstring exige array nao vazio); comportamento atual
    assert add_elements([], 1) == 0


def test_r2_array_vazio_com_k_zero():
    assert add_elements([], 0) == 0


# ---------------------------------------------------------------------------
# Caminhos do codigo: generator + filtro + soma
# ---------------------------------------------------------------------------

def test_caminho_filtro_aceita_e_rejeita_na_mesma_janela():
    arr = [5, 500, 50, 5000]
    # 5 e 50 entram; 500 e 5000 ficam de fora
    assert add_elements(arr, 4) == 55


def test_caminho_elementos_repetidos():
    arr = [7, 7, 7, 700]
    assert add_elements(arr, 4) == 21


def test_caminho_ordem_nao_altera_resultado_da_soma():
    assert add_elements([3, 21, 4000], 3) == add_elements([4000, 21, 3], 3)
