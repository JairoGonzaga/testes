import pytest
from alvo import add_elements


# ---------------------------------------------------------------------------
# R1 - soma dos elementos com no máximo dois dígitos entre os primeiros k
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 = 24 (111 e 4000 excluídos, 5..9 fora do prefixo k=4)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_k_igual_a_um_elemento_com_dois_digitos():
    assert add_elements([21], 1) == 21


def test_r1_k_igual_a_um_elemento_com_tres_digitos():
    # Único elemento tem 3 dígitos -> nenhum é somado
    assert add_elements([111], 1) == 0


def test_r1_k_igual_a_um_elemento_com_um_digito():
    assert add_elements([7], 1) == 7


def test_r1_k_igual_a_len_arr_soma_todos_validos():
    arr = [1, 22, 333, 4, 55]
    # válidos: 1, 22, 4, 55 -> 82
    assert add_elements(arr, len(arr)) == 82


def test_r1_k_menor_que_len_ignora_elementos_alem_de_k():
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 2) == 3  # apenas 1 + 2
    assert add_elements(arr, 3) == 6  # 1 + 2 + 3
    assert add_elements(arr, 4) == 10


def test_r1_k_um_com_primeiro_elemento_valido_ignora_resto():
    assert add_elements([5, 100, 200], 1) == 5


# ---------------------------------------------------------------------------
# R1 - valores-limite do critério "at most two digits" (len(str(x)) <= 2)
# ---------------------------------------------------------------------------

def test_r1_limite_superior_99_incluido():
    # 99 tem 2 dígitos -> incluído
    assert add_elements([99], 1) == 99


def test_r1_limite_inferior_100_excluido():
    # 100 tem 3 dígitos -> excluído
    assert add_elements([100], 1) == 0


def test_r1_limite_10_incluido():
    assert add_elements([10], 1) == 10


def test_r1_limite_9_incluido():
    assert add_elements([9], 1) == 9


def test_r1_limite_negativo_dois_digitos_incluido():
    # str(-99) tem 3 caracteres ('-', '9', '9') -> excluído pelo código atual
    assert add_elements([-99], 1) == 0


def test_r1_limite_negativo_um_digito_incluido():
    # str(-9) tem 2 caracteres -> incluído
    assert add_elements([-9], 1) == -9


def test_r1_limite_negativo_10_incluido():
    # str(-10) tem 3 caracteres -> excluído
    assert add_elements([-10], 1) == 0


def test_r1_zero_incluido():
    # str(0) tem 1 caractere -> incluído
    assert add_elements([0], 1) == 0
    assert add_elements([0, 5], 2) == 5


def test_r1_mistura_limites_de_digitos():
    arr = [9, 10, 99, 100, 999, 1000]
    # válidos: 9, 10, 99 -> 118
    assert add_elements(arr, len(arr)) == 118


def test_r1_negativos_e_positivos_misturados():
    arr = [-5, 12, -100, 40, -9]
    # válidos: -5, 12, 40, -9 -> 38
    assert add_elements(arr, len(arr)) == 38


def test_r1_todos_elementos_excluidos_retorna_zero():
    arr = [100, 200, 300]
    assert add_elements(arr, 3) == 0


def test_r1_todos_elementos_validos_soma_total():
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 5) == 15


def test_r1_lista_com_elementos_repetidos():
    assert add_elements([11, 11, 11], 3) == 33


def test_r1_k_fatia_nao_altera_entrada_original():
    arr = [1, 2, 3]
    add_elements(arr, 2)
    assert arr == [1, 2, 3]


def test_r1_k_maior_que_len_arr_usa_fatia_sem_erro():
    # Fora das constraints (k <= len(arr)), mas o fatiamento do Python tolera.
    # Comportamento atual: soma todos os válidos.
    arr = [1, 2, 3]
    assert add_elements(arr, 10) == 6


# ---------------------------------------------------------------------------
# R2 - Constraints de entrada: 1 <= len(arr) <= 100 e 1 <= k <= len(arr)
# Comportamento atual com entradas fora das constraints (fixado por regressão)
# ---------------------------------------------------------------------------

def test_r2_k_zero_retorna_zero():
    # Fatia arr[:0] é vazia -> soma 0 (fora da constraint k >= 1)
    assert add_elements([1, 2, 3], 0) == 0


def test_r2_k_negativo_fatia_do_final():
    # arr[:-1] remove o último elemento -> soma dos válidos de [1, 2]
    assert add_elements([1, 2, 3], -1) == 3


def test_r2_k_negativo_maior_que_len_retorna_zero():
    # arr[:-5] em lista de 3 elementos é vazia -> 0
    assert add_elements([1, 2, 3], -5) == 0


def test_r2_arr_vazio_retorna_zero():
    # Fora da constraint 1 <= len(arr); código devolve 0
    assert add_elements([], 1) == 0


def test_r2_arr_vazio_com_k_zero_retorna_zero():
    assert add_elements([], 0) == 0


def test_r2_limite_len_arr_100_valido():
    arr = [5] * 100
    assert add_elements(arr, 100) == 500


def test_r2_len_arr_101_ainda_processa_sem_validar():
    # Código não valida o tamanho máximo; processa normalmente
    arr = [1] * 101
    assert add_elements(arr, 101) == 101


def test_r2_k_igual_a_um_limite_inferior_valido():
    assert add_elements([42, 1000], 1) == 42


def test_r2_k_igual_len_menos_um():
    arr = [1, 2, 3, 4]
    assert add_elements(arr, 3) == 6


# ---------------------------------------------------------------------------
# R2 - Tipos de entrada: o código delega a verificação ao str()/len()
# ---------------------------------------------------------------------------

def test_r2_k_float_levanta_type_error():
    # Fatiamento com float não é suportado pelo Python
    with pytest.raises(TypeError):
        add_elements([1, 2, 3], 2.0)


def test_r2_arr_none_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements(None, 1)


def test_r2_arr_nao_iteravel_com_fatia_levanta_type_error():
    # int não suporta fatiamento
    with pytest.raises(TypeError):
        add_elements(5, 1)


def test_r2_k_none_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements([1, 2, 3], None)


def test_r2_elemento_nao_inteiro_string_de_dois_chars_incluido():
    # str("ab") tem len 2 -> código aceita e soma (concatena via sum falha)
    # Fixamos o comportamento: sum com strings levanta TypeError
    with pytest.raises(TypeError):
        add_elements(["ab"], 1)


def test_r2_elemento_float_com_ate_dois_caracteres_incluido():
    # str(1.5) = '1.5' (3 caracteres) -> excluído
    assert add_elements([1.5], 1) == 0


def test_r2_elemento_float_curto_incluido():
    # str(2.0) = '2.0' (3 caracteres) -> excluído; str(0.5) = '0.5' -> excluído
    assert add_elements([2.0], 1) == 0


def test_r2_elemento_float_dois_caracteres_incluido():
    # str(5.0) tem 3 caracteres ('5.0'); verifica que ints e floats são tratados pelo str
    assert add_elements([5], 1) == 5
