import pytest
from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_docstring_negativo_com_dois_digitos_e_positivo_com_dois_digitos():
    # -1 -> soma -1 (nao conta); 11 -> soma 2 (conta); -11 -> -1+1=0 (nao conta)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_docstring_todos_positivos_de_um_digito():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 - Caminho: lista vazia e lista de um elemento
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_nao_entra_no_laco_e_retorna_zero():
    assert count_nums([]) == 0


def test_r1_um_unico_elemento_positivo_que_conta():
    assert count_nums([5]) == 1


def test_r1_um_unico_elemento_que_nao_conta():
    assert count_nums([0]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho: ramo `if n < 0` (valores-limite em torno de zero)
# ---------------------------------------------------------------------------

def test_r1_zero_nao_entra_no_ramo_negativo_e_soma_zero():
    # n = 0 -> str "0" -> [0] -> soma 0 -> nao conta
    assert count_nums([0]) == 0


def test_r1_menos_um_entra_no_ramo_negativo():
    # -1 -> n=1, neg=-1 -> digits [-1] -> soma -1 -> nao conta
    assert count_nums([-1]) == 0


def test_r1_um_entra_no_ramo_nao_negativo():
    # 1 -> digits [1] -> soma 1 -> conta
    assert count_nums([1]) == 1


def test_r1_menos_zero_igual_zero_nao_entra_no_ramo_negativo():
    # -0 == 0 em Python, nao e < 0 -> soma 0 -> nao conta
    assert count_nums([-0]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho: `digits_sum` com multiplos digitos e sinal
# ---------------------------------------------------------------------------

def test_r1_positivo_multiplos_digitos_soma_positiva_conta():
    # 123 -> 1+2+3 = 6 > 0 -> conta
    assert count_nums([123]) == 1


def test_r1_negativo_primeiro_digito_negativo_soma_positiva_conta():
    # -123 -> -1+2+3 = 4 > 0 -> conta
    assert count_nums([-123]) == 1


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -11 -> -1+1 = 0 -> nao conta (limite de "> 0")
    assert count_nums([-11]) == 0


def test_r1_negativo_soma_um_conta():
    # -10 -> -1+0 = -1 -> nao conta
    # -21 -> -2+1 = -1 -> nao conta
    # -12 -> -1+2 = 1 -> conta
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_menos_um_nao_conta():
    assert count_nums([-10]) == 0


def test_r1_negativo_soma_dois_conta():
    # -13 -> -1+3 = 2 > 0
    assert count_nums([-13]) == 1


def test_r1_positivo_soma_exatamente_zero_so_com_zero_digitos():
    # 0 e o unico inteiro nao negativo com soma 0 -> nao conta
    assert count_nums([0, 0, 0]) == 0


def test_r1_positivo_com_digito_zero_mas_soma_positiva_conta():
    # 10 -> 1+0 = 1 -> conta
    assert count_nums([10]) == 1


def test_r1_negativo_muitos_digitos_soma_negativa_nao_conta():
    # -1000 -> -1+0+0+0 = -1 -> nao conta
    assert count_nums([-1000]) == 0


def test_r1_negativo_muitos_digitos_soma_positiva_conta():
    # -1999 -> -1+9+9+9 = 26 -> conta
    assert count_nums([-1999]) == 1


def test_r1_negativo_com_zeros_intermediarios_soma_positiva_conta():
    # -1001 -> -1+0+0+1 = 0 -> nao conta
    # -1002 -> -1+0+0+2 = 1 -> conta
    assert count_nums([-1001]) == 0
    assert count_nums([-1002]) == 1


# ---------------------------------------------------------------------------
# R1 - Caminho: `filter(lambda x: x > 0)` (limite do filtro)
# ---------------------------------------------------------------------------

def test_r1_filtro_descarta_soma_zero_e_negativa_e_mantem_positiva():
    # 0 -> 0 (fora), -1 -> -1 (fora), 1 -> 1 (dentro)
    assert count_nums([0, -1, 1]) == 1


def test_r1_filtro_todos_com_soma_nao_positiva_retorna_zero():
    assert count_nums([0, -1, -10, -11]) == 0


def test_r1_filtro_todos_com_soma_positiva_retorna_tamanho():
    assert count_nums([1, 2, 3, 10, 100]) == 5


def test_r1_contagem_mista_com_valores_de_fronteira():
    # 1->1 ok, -1->-1 fora, -11->0 fora, -12->1 ok, 0->0 fora, 9->9 ok
    assert count_nums([1, -1, -11, -12, 0, 9]) == 3


# ---------------------------------------------------------------------------
# R1 - Caminho: list comprehension de digits_sum sobre o arr
# ---------------------------------------------------------------------------

def test_r1_ordem_dos_elementos_nao_altera_contagem():
    assert count_nums([-1, 11, -11]) == count_nums([-11, 11, -1]) == 1


def test_r1_elementos_repetidos_sao_contados_individualmente():
    assert count_nums([5, 5, 5]) == 3


def test_r1_mistura_positivos_e_negativos_grande():
    # 1->1 ok, -2->-2 fora, 3->3 ok, -4->-4 fora, 55->10 ok, -55->0 fora
    assert count_nums([1, -2, 3, -4, 55, -55]) == 3


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual do codigo)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_none_levanta_type_error():
    # Iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        count_nums(None)


def test_r1_entrada_nao_iteravel_int_levanta_type_error():
    with pytest.raises(TypeError):
        count_nums(5)


def test_r1_elemento_nao_inteiro_float_levanta_value_error():
    # str(1.5) = "1.5" -> int("."), ValueError
    with pytest.raises(ValueError):
        count_nums([1.5])


def test_r1_elemento_string_levanta_type_error():
    # n < 0 com str levanta TypeError
    with pytest.raises(TypeError):
        count_nums(["12"])


def test_r1_elemento_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_nums([None])
