import pytest
from alvo import add_elements


# ---------------------------------------------------------------------------
# R1 - Soma dos elementos com no máximo dois dígitos entre os primeiros k
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 = 24 (111 e 4000 excluídos; 5..9 fora dos k=4 primeiros)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_soma_de_todos_os_elementos_quando_k_igual_ao_tamanho():
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    # Elementos com até 2 dígitos: 21, 3, 5, 6, 7, 8, 9 -> 59
    assert add_elements(arr, len(arr)) == 59


def test_r1_considera_apenas_os_primeiros_k_elementos():
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 2) == 3
    assert add_elements(arr, 3) == 6
    assert add_elements(arr, 5) == 15


# ---------------------------------------------------------------------------
# R1 - Limite de dígitos (fronteira: 1 e 2 dígitos incluídos; 3 excluídos)
# ---------------------------------------------------------------------------

def test_r1_limite_dois_digitos_incluido():
    # 99 tem exatamente 2 dígitos -> incluído
    assert add_elements([99], 1) == 99


def test_r1_limite_tres_digitos_excluido():
    # 100 tem 3 dígitos -> excluído
    assert add_elements([100], 1) == 0


def test_r1_limite_um_digito_incluido():
    assert add_elements([7], 1) == 7


def test_r1_zero_incluido():
    # 0 tem 1 dígito em str(0) -> incluído, soma 0
    assert add_elements([0], 1) == 0


def test_r1_numeros_negativos_com_ate_dois_digitos_incluidos():
    # str(-9) == "-9" tem 2 caracteres -> incluído
    assert add_elements([-9], 1) == -9
    # str(-10) == "-10" tem 3 caracteres -> excluído
    assert add_elements([-10], 1) == 0


def test_r1_negativo_com_tres_caracteres_excluido():
    assert add_elements([-99, -100], 2) == -99


def test_r1_todos_excluidos_retorna_zero():
    arr = [100, 200, 1000]
    assert add_elements(arr, 3) == 0


def test_r1_todos_incluidos():
    arr = [1, 10, 99]
    assert add_elements(arr, 3) == 110


# ---------------------------------------------------------------------------
# R2 - Restrição 1: 1 <= len(arr) <= 100 (comportamento com tamanho válido)
# ---------------------------------------------------------------------------

def test_r2_tamanho_minimo_um_elemento():
    assert add_elements([5], 1) == 5


def test_r2_tamanho_maximo_cem_elementos():
    arr = list(range(1, 101))  # 1..100
    # Elementos com até 2 dígitos: 1..99 -> soma 4950; 100 é excluído
    assert add_elements(arr, 100) == sum(range(1, 100))


# ---------------------------------------------------------------------------
# R2 - Restrição 2: 1 <= k <= len(arr) (fronteiras de k)
# ---------------------------------------------------------------------------

def test_r2_k_minimo_um():
    arr = [4, 5, 6]
    assert add_elements(arr, 1) == 4


def test_r2_k_igual_ao_tamanho():
    arr = [4, 5, 6]
    assert add_elements(arr, 3) == 15


def test_r2_k_um_abaixo_do_tamanho():
    arr = [4, 5, 6]
    assert add_elements(arr, 2) == 9


def test_r2_k_zero_retorna_zero_por_fatiamento():
    # Fora da restrição (k < 1). Comportamento atual: arr[:0] é vazio -> 0
    assert add_elements([1, 2, 3], 0) == 0


def test_r2_k_maior_que_tamanho_usa_todos_os_elementos():
    # Fora da restrição (k > len). Comportamento atual: fatiamento limita ao tamanho
    arr = [1, 2, 3]
    assert add_elements(arr, 10) == 6


def test_r2_k_negativo_fatia_a_partir_do_fim():
    # Fora da restrição (k < 0). Comportamento atual: arr[:-1] remove o último
    arr = [1, 2, 3, 4]
    assert add_elements(arr, -1) == 6  # 1 + 2 + 3


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos (comportamento atual)
# ---------------------------------------------------------------------------

def test_entrada_lista_vazia_retorna_zero():
    # Fora da restrição (len >= 1). Comportamento atual: soma vazia -> 0
    assert add_elements([], 0) == 0


def test_entrada_arr_nao_sequencia_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements(None, 1)


def test_entrada_k_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements([1, 2, 3], "2")


def test_entrada_k_float_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements([1, 2, 3], 2.0)


def test_entrada_elemento_nao_inteiro_com_dois_digitos_e_incluido():
    # Comportamento atual: str() é aplicado a qualquer elemento
    assert add_elements(["a", 5], 2) == 5  # "a" tem 1 caractere e somar str+int falha
</br>
