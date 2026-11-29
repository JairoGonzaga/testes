import pytest
from alvo import add_elements


# ---------------------------------------------------------------------------
# R1 - Soma dos elementos com no máximo dois dígitos dentro dos primeiros k
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 = 24 (111 e 4000 excluídos por terem 3+ dígitos)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_soma_todos_elementos_de_dois_digitos_ou_menos_na_janela():
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 5) == 15


def test_r1_ignora_elementos_com_tres_ou_mais_digitos_na_janela():
    arr = [100, 200, 300]
    assert add_elements(arr, 3) == 0


def test_r1_ignora_elementos_alem_de_k_mesmo_que_tenham_dois_digitos():
    # Só os 2 primeiros são considerados: 10 + 20 = 30; 30 e 40 ficam de fora
    arr = [10, 20, 30, 40]
    assert add_elements(arr, 2) == 30


def test_r1_considera_apenas_primeiros_k_elementos_incluindo_fronteira():
    # k=3 inclui exatamente os três primeiros; o quarto (99) não entra
    arr = [1, 2, 3, 99]
    assert add_elements(arr, 3) == 6
    assert add_elements(arr, 4) == 105


# ---------------------------------------------------------------------------
# R1 - Valores-limite de dígitos (comparação len(str(elem)) <= 2)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_um_digito_entra():
    assert add_elements([0], 1) == 0
    assert add_elements([7], 1) == 7


def test_r1_limite_dois_digitos_entra():
    # 99 tem exatamente 2 dígitos -> incluído
    assert add_elements([99], 1) == 99


def test_r1_limite_tres_digitos_fica_de_fora():
    # 100 tem 3 dígitos -> excluído
    assert add_elements([100], 1) == 0


def test_r1_limite_dois_digitos_negativos_entram():
    # str(-99) == "-99" tem len 3 -> excluído pela regra atual
    assert add_elements([-99], 1) == 0


def test_r1_negativo_de_um_digito_tem_len_dois_e_entra():
    # str(-9) == "-9" tem len 2 -> incluído
    assert add_elements([-9], 1) == -9


def test_r1_negativo_de_dois_digitos_excluido_por_len_tres():
    # str(-10) == "-10" tem len 3 -> excluído
    assert add_elements([-10], 1) == 0


def test_r1_mistura_de_limites_na_mesma_janela():
    # 5 (1 dígito) e 10 (2 dígitos) entram; 100 (3) e 1000 (4) ficam de fora
    arr = [5, 100, 10, 1000]
    assert add_elements(arr, 4) == 15


# ---------------------------------------------------------------------------
# R1 - Valores negativos e zero
# ---------------------------------------------------------------------------

def test_r1_zero_e_incluido():
    assert add_elements([0, 0, 0], 3) == 0


def test_r1_negativos_pequenos_somam_corretamente():
    # -1 (len 2) e -5 (len 2) entram
    assert add_elements([-1, -5, 3], 3) == -3




# ---------------------------------------------------------------------------
# R1 - Limites de k (1 <= k <= len(arr))
# ---------------------------------------------------------------------------

def test_r1_k_igual_a_um_considera_somente_primeiro_elemento():
    arr = [5, 6, 7]
    assert add_elements(arr, 1) == 5


def test_r1_k_igual_a_um_primeiro_elemento_grande_retorna_zero():
    arr = [500, 6, 7]
    assert add_elements(arr, 1) == 0


def test_r1_k_igual_ao_tamanho_do_array_considera_todos():
    arr = [1, 22, 333]
    assert add_elements(arr, len(arr)) == 23


def test_r1_k_igual_ao_tamanho_com_elementos_todos_grandes():
    arr = [100, 200, 300]
    assert add_elements(arr, len(arr)) == 0


def test_r1_k_um_menor_que_tamanho_exclui_ultimo_elemento():
    arr = [1, 2, 3]
    assert add_elements(arr, len(arr) - 1) == 3


# ---------------------------------------------------------------------------
# R1 - Tamanho do array (1 <= len(arr) <= 100)
# ---------------------------------------------------------------------------

def test_r1_array_de_tamanho_minimo_um_elemento_valido():
    assert add_elements([42], 1) == 42


def test_r1_array_de_tamanho_minimo_um_elemento_invalido():
    assert add_elements([420], 1) == 0


def test_r1_array_de_tamanho_maximo_100():
    arr = [1] * 100
    assert add_elements(arr, 100) == 100


def test_r1_array_de_tamanho_maximo_com_k_parcial():
    arr = [2] * 100
    assert add_elements(arr, 50) == 100


def test_r1_array_de_tamanho_maximo_com_elementos_grandes_misturados():
    arr = [10 if i % 2 == 0 else 1000 for i in range(100)]
    # 50 elementos de valor 10 entram; 50 de valor 1000 não
    assert add_elements(arr, 100) == 500


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_k_zero_retorna_zero_por_fatiamento_vazio():
    # arr[:0] é vazio -> soma 0 (código atual não valida k)
    assert add_elements([1, 2, 3], 0) == 0


def test_r1_k_maior_que_tamanho_considera_todo_o_array():
    # arr[:k] com k > len(arr) equivale a arr inteiro
    assert add_elements([1, 2, 3], 10) == 6


def test_r1_k_negativo_fatia_a_partir_do_fim():
    # arr[:-1] remove o último elemento
    arr = [1, 2, 3, 4]
    assert add_elements(arr, -1) == 6


def test_r1_k_negativo_muito_grande_retorna_zero():
    # arr[:-10] com len 3 é vazio
    assert add_elements([1, 2, 3], -10) == 0


def test_r1_array_vazio_retorna_zero():
    # Viola a regra "non-empty", mas o comportamento atual é retornar 0
    assert add_elements([], 1) == 0


def test_r1_array_vazio_com_k_zero_retorna_zero():
    assert add_elements([], 0) == 0


# ---------------------------------------------------------------------------
# R1 - Tipos de retorno e casos especiais
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    result = add_elements([1, 2, 3], 3)
    assert isinstance(result, int)
    assert result == 6


def test_r1_retorno_zero_quando_nenhum_elemento_qualifica():
    assert add_elements([1000, 2000, 3000], 3) == 0


def test_r1_elemento_unico_limite_exato_dois_digitos_negativo_len_tres():
    # -99 -> len 3 (sinal conta) -> excluído
    assert add_elements([-99], 1) == 0


def test_r1_soma_de_valores_repetidos_dentro_da_janela():
    arr = [11, 11, 11, 11]
    assert add_elements(arr, 4) == 44


def test_r1_ordem_dos_elementos_nao_altera_a_soma_da_janela():
    assert add_elements([3, 21, 4000], 2) == add_elements([21, 3, 4000], 2)


# ---------------------------------------------------------------------------
# R1 - Parametrizado: cobertura ampla dos caminhos (if / generator / slice)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "arr, k, esperado",
    [
        ([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4, 24),
        ([111, 21, 3, 4000, 5, 6, 7, 8, 9], 9, 59),
        ([1], 1, 1),
        ([100], 1, 0),
        ([99], 1, 99),
        ([9, 10, 99, 100], 4, 118),
        ([0, -1, -9, -10], 4, -10),
        ([5, 5, 5], 2, 10),
    ],
)
def test_r1_parametrizado_valores_conhecidos(arr, k, esperado):
    assert add_elements(arr, k) == esperado
