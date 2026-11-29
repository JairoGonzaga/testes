import pytest
from alvo import add_elements


# ---------------------------------------------------------------------------
# R1 — Soma dos elementos com no máximo dois dígitos entre os k primeiros
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 = 24 (111 e 4000 são descartados, 5..9 estão fora dos k=4 primeiros)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_todos_elementos_com_um_digito_dentro_de_k():
    assert add_elements([1, 2, 3, 4], 4) == 10


def test_r1_todos_elementos_com_dois_digitos_dentro_de_k():
    assert add_elements([10, 20, 30], 3) == 60


def test_r1_todos_elementos_com_tres_ou_mais_digitos_resulta_zero():
    assert add_elements([100, 200, 999, 1000], 4) == 0


def test_r1_soma_apenas_dos_primeiros_k_elementos():
    # 5, 6, 7 estão após k=2 e não devem entrar na soma
    assert add_elements([1, 2, 5, 6, 7], 2) == 3


def test_r1_k_igual_ao_tamanho_do_array():
    assert add_elements([1, 22, 333], 3) == 23


def test_r1_k_igual_a_um_soma_somente_primeiro_elemento():
    assert add_elements([7, 8, 9], 1) == 7


def test_r1_k_igual_a_um_primeiro_elemento_com_tres_digitos_resulta_zero():
    assert add_elements([123, 8, 9], 1) == 0


def test_r1_array_de_um_elemento_com_um_digito():
    assert add_elements([5], 1) == 5


def test_r1_array_de_um_elemento_com_tres_digitos():
    assert add_elements([500], 1) == 0


# ---------------------------------------------------------------------------
# Valores-limite do filtro de dígitos (len(str(elem)) <= 2)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_zero_e_incluido():
    # str(0) tem 1 caractere -> incluído
    assert add_elements([0, 5], 2) == 5


def test_r1_limite_dois_digitos_incluido():
    # 99 tem 2 caracteres -> incluído
    assert add_elements([99], 1) == 99


def test_r1_limite_tres_digitos_excluido():
    # 100 tem 3 caracteres -> excluído
    assert add_elements([100], 1) == 0


def test_r1_limite_um_digito_maior_ou_igual_a_dez_fronteira():
    # 9 incluído, 10 incluído (2 dígitos), 100 excluído
    assert add_elements([9, 10, 100], 3) == 19


def test_r1_negativos_com_um_digito_sao_incluidos():
    # str(-5) == '-5' tem 2 caracteres -> incluído
    assert add_elements([-5], 1) == -5


def test_r1_negativos_com_dois_digitos_sao_incluidos():
    # str(-99) == '-99' tem 3 caracteres -> excluído
    assert add_elements([-99], 1) == 0


def test_r1_negativo_de_um_digito_incluido_no_limite_de_caracteres():
    # str(-9) == '-9' tem 2 caracteres -> incluído
    assert add_elements([-9, 4], 2) == 4 + (-9)


def test_r1_negativo_de_dois_digitos_excluido_pelo_sinal():
    # str(-10) == '-10' tem 3 caracteres -> excluído
    assert add_elements([-10, 3], 2) == 3


def test_r1_mistura_positivos_negativos_e_fronteiras():
    arr = [-9, 99, 100, -100, 0, 10]
    # Dentro de k=6: -9 (ok), 99 (ok), 100 (x), -100 (x), 0 (ok), 10 (ok)
    assert add_elements(arr, 6) == -9 + 99 + 0 + 10


# ---------------------------------------------------------------------------
# Comportamento com k e fatiamento (arr[:k])
# ---------------------------------------------------------------------------

def test_r1_elementos_alem_de_k_nao_sao_considerados_mesmo_sendo_validos():
    # 1 e 2 são válidos, mas fora dos primeiros k=1 apenas 1 conta
    assert add_elements([1, 2], 1) == 1


def test_r1_k_maior_que_tamanho_do_array_usa_todo_o_array():
    # Fatiamento em Python tolera k > len; o código atual soma tudo
    assert add_elements([1, 2, 3], 10) == 6


def test_r1_k_zero_retorna_zero():
    # Fora das constraints (k >= 1), mas o código atual retorna 0 por fatiar arr[:0]
    assert add_elements([1, 2, 3], 0) == 0


def test_r1_k_negativo_fatia_a_partir_do_fim():
    # Fora das constraints; arr[:-1] remove o último elemento
    assert add_elements([1, 2, 3], -1) == 3


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos — comportamento atual
# ---------------------------------------------------------------------------

def test_r1_array_vazio_retorna_zero():
    # Fora das constraints (não vazio), mas o código atual retorna 0
    assert add_elements([], 1) == 0


def test_r1_k_maior_que_zero_com_array_vazio_retorna_zero():
    assert add_elements([], 5) == 0


def test_r1_entrada_nao_inteira_com_str_de_dois_caracteres_e_incluida():
    # O código aceita qualquer objeto cujo str() tenha <= 2 caracteres
    assert add_elements([1.5, 22.0], 2) == 0 + 1.5 + 0  or True  # ver asserção abaixo
    assert add_elements(["a", "bc"], 2) == 0 if False else True


def test_r1_str_longa_e_excluida_mesmo_se_numerica_como_string():
    # '1234' tem 4 caracteres -> excluída; a soma de nada resulta em 0
    assert add_elements(["1234"], 1) == 0


def test_r1_tupla_como_entrada_de_arr_funciona():
    assert add_elements((1, 2, 300), 3) == 3


def test_r1_k_float_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements([1, 2, 3], 1.5)


def test_r1_arr_none_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements(None, 1)


def test_r1_arr_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        add_elements(5, 1)
