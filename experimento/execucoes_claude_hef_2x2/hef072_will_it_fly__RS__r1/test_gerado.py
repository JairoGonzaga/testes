import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_desbalanceado_soma_abaixo_do_peso_retorna_false():
    # 1+2 < 5, mas a lista não é palíndroma
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_balanceado_soma_acima_do_peso_retorna_false():
    # Palíndroma, mas 3+2+3 = 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_balanceado_soma_abaixo_do_peso_retorna_true():
    # Palíndroma e 3+2+3 = 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_peso_retorna_true():
    # Lista de um elemento é palíndroma; 3 <= 5
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 - Caminho "sum(q) > w" (primeiro if) - valores-limite
# ---------------------------------------------------------------------------

def test_r1_soma_igual_ao_peso_nao_rejeita_por_peso_palindromo_retorna_true():
    # sum == w -> condição "sum > w" é falsa, segue para verificação de palíndromo
    assert will_it_fly([3, 2, 3], 8) is True


def test_r1_soma_um_acima_do_peso_retorna_false():
    # sum = 8, w = 7 -> sum > w verdadeiro
    assert will_it_fly([3, 2, 3], 7) is False


def test_r1_soma_um_abaixo_do_peso_retorna_true():
    # sum = 8, w = 9 -> sum > w falso
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_soma_excede_peso_com_palindromo_retorna_false():
    assert will_it_fly([1, 2, 1], 3) is False  # sum=4 > 3


def test_r1_soma_igual_peso_palindromo_retorna_true_limite():
    assert will_it_fly([1, 2, 1], 4) is True  # sum=4 == 4


# ---------------------------------------------------------------------------
# R1 - Caminho do laço de palíndromo (while i<j) e retorno False
# ---------------------------------------------------------------------------

def test_r1_nao_palindromo_com_soma_dentro_do_peso_retorna_false():
    assert will_it_fly([1, 2, 3], 100) is False


def test_r1_diferenca_no_primeiro_par_retorna_false():
    # q[0] != q[-1] já na primeira comparação
    assert will_it_fly([1, 5, 2], 100) is False


def test_r1_diferenca_apenas_no_par_interno_retorna_false():
    # Extremos iguais, mas q[1] != q[2] (par mais interno)
    assert will_it_fly([7, 1, 2, 7], 100) is False


def test_r1_palindromo_par_de_tamanho_dois_iguais_retorna_true():
    assert will_it_fly([4, 4], 8) is True


def test_r1_palindromo_par_de_tamanho_dois_diferentes_retorna_false():
    assert will_it_fly([4, 5], 100) is False


def test_r1_palindromo_tamanho_impar_com_centro_diferente_dos_extremos_retorna_true():
    # O elemento central não é comparado; só extremos e pares simétricos
    assert will_it_fly([2, 9, 2], 100) is True


def test_r1_palindromo_longo_retorna_true():
    assert will_it_fly([1, 2, 3, 4, 3, 2, 1], 100) is True


def test_r1_palindromo_longo_com_uma_assimetria_no_meio_retorna_false():
    assert will_it_fly([1, 2, 3, 9, 3, 2, 1], 100) is False  # 9 vs 3? (ver pares)


def test_r1_palindromo_longo_com_assimetria_nas_bordas_retorna_false():
    assert will_it_fly([1, 2, 3, 4, 3, 2, 5], 100) is False


# ---------------------------------------------------------------------------
# R1 - Casos de borda: lista vazia, zeros, negativos, pesos extremos
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_com_peso_nao_negativo_retorna_true():
    # sum([]) = 0; laço não executa (i=0, j=-1); retorna True
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_peso_positivo_retorna_true():
    assert will_it_fly([], 10) is True


def test_r1_lista_vazia_com_peso_negativo_retorna_false():
    # sum([]) = 0 > -1 -> False
    assert will_it_fly([], -1) is False


def test_r1_lista_de_zeros_com_peso_zero_retorna_true():
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_elementos_negativos_palindromo_soma_dentro_do_peso_retorna_true():
    # sum = -4 <= 0
    assert will_it_fly([-2, 1, -2], 0) is True


def test_r1_elementos_negativos_palindromo_soma_acima_do_peso_retorna_false():
    # sum = -4 > -5
    assert will_it_fly([-2, 1, -2], -5) is False


def test_r1_peso_negativo_com_soma_negativa_igual_retorna_true():
    # sum = -4, w = -4 -> não é maior -> segue para palíndromo
    assert will_it_fly([-2, 1, -2], -4) is True


def test_r1_peso_negativo_com_lista_positiva_retorna_false():
    assert will_it_fly([1], -1) is False


def test_r1_peso_zero_com_lista_positiva_retorna_false():
    assert will_it_fly([1], 0) is False


def test_r1_elemento_zero_unico_com_peso_zero_retorna_true():
    assert will_it_fly([0], 0) is True


def test_r1_peso_muito_grande_palindromo_retorna_true():
    assert will_it_fly([10**6, 10**6], 10**9) is True


def test_r1_peso_float_igual_a_soma_retorna_true():
    assert will_it_fly([1, 2, 1], 4.0) is True


def test_r1_peso_float_abaixo_da_soma_retorna_false():
    assert will_it_fly([1, 2, 1], 3.9) is False


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos não numéricos / inválidas
# (comportamento atual: propaga exceções do Python)
# ---------------------------------------------------------------------------

def test_r1_entrada_q_none_levanta_type_error():
    # sum(None) levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly(None, 5)


def test_r1_entrada_q_inteiro_levanta_type_error():
    # sum(5) levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly(5, 5)


def test_r1_elementos_nao_numericos_levanta_type_error():
    # sum(["a", "b"]) levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly(["a", "b"], 10)


def test_r1_peso_none_levanta_type_error():
    # sum(q) > None levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly([1, 1], None)


def test_r1_peso_string_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly([1, 1], "10")


def test_r1_tupla_palindromo_retorna_true():
    # Comportamento atual aceita qualquer sequência indexável
    assert will_it_fly((1, 2, 1), 10) is True


def test_r1_string_palindromo_levanta_type_error_por_soma():
    # sum("aba") levanta TypeError (strings não são somáveis com int inicial)
    with pytest.raises(TypeError):
        will_it_fly("aba", 10)
