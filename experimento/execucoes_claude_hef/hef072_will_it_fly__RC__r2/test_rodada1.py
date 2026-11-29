import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_desbalanceado_soma_dentro_do_limite_retorna_false():
    # 1+2 < 5, mas a lista não é palíndromo
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_palindromo_soma_acima_do_limite_retorna_false():
    # Palíndromo, mas 3+2+3 = 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_palindromo_soma_dentro_do_limite_retorna_true():
    # Palíndromo e 3+2+3 = 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_limite_retorna_true():
    # Lista de um elemento é palíndromo e 3 <= 5
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 - Ramo da soma (if sum(q) > w)
# ---------------------------------------------------------------------------

def test_r1_soma_maior_que_w_retorna_false_mesmo_palindromo():
    assert will_it_fly([5, 5], 9) is False  # soma 10 > 9


def test_r1_soma_igual_a_w_nao_reprova_pela_soma_palindromo_retorna_true():
    # Limite: sum == w -> condição "sum > w" é falsa -> segue para o laço
    assert will_it_fly([3, 2, 3], 8) is True


def test_r1_soma_um_acima_de_w_retorna_false():
    # Limite: sum == w + 1
    assert will_it_fly([3, 2, 3], 7) is False


def test_r1_soma_um_abaixo_de_w_retorna_true():
    # Limite: sum == w - 1
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_soma_igual_a_w_palindromo_ok_retorna_true_limite_inferior_exato():
    assert will_it_fly([1, 2, 1], 4) is True  # soma 4 == w 4


def test_r1_soma_igual_a_w_nao_palindromo_retorna_false():
    # Soma == w não reprova pela soma; falha pelo laço (não é palíndromo)
    assert will_it_fly([1, 2], 3) is False


def test_r1_soma_maior_que_w_nao_palindromo_retorna_false():
    # Ambas as condições falham; a soma é verificada primeiro
    assert will_it_fly([1, 2], 2) is False


# ---------------------------------------------------------------------------
# R1 - Laço de verificação de palíndromo (while i<j / if q[i] != q[j])
# ---------------------------------------------------------------------------

def test_r1_palindromo_par_retorna_true():
    assert will_it_fly([2, 4, 4, 2], 100) is True


def test_r1_palindromo_impar_retorna_true():
    assert will_it_fly([1, 2, 3, 2, 1], 100) is True


def test_r1_primeiro_e_ultimo_diferentes_retorna_false():
    assert will_it_fly([1, 2, 3], 100) is False


def test_r1_diferenca_no_meio_com_extremos_iguais_retorna_false():
    # Extremos iguais, mas o laço percorre e encontra divergência interna
    assert will_it_fly([1, 2, 3, 4, 1], 100) is False


def test_r1_diferenca_apenas_no_segundo_par_retorna_false():
    assert will_it_fly([7, 1, 2, 1, 8], 100) is False


def test_r1_lista_vazia_retorna_true():
    # sum([]) == 0 <= w; laço não executa (i=0, j=-1); retorna True
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_w_positivo_retorna_true():
    assert will_it_fly([], 10) is True


def test_r1_elemento_unico_com_soma_acima_de_w_retorna_false():
    # Ramo da soma prevalece sobre o laço
    assert will_it_fly([10], 5) is False


def test_r1_dois_elementos_iguais_retorna_true():
    assert will_it_fly([4, 4], 8) is True


def test_r1_dois_elementos_diferentes_retorna_false():
    assert will_it_fly([4, 5], 100) is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite e casos de borda numéricos
# ---------------------------------------------------------------------------

def test_r1_w_zero_lista_vazia_retorna_true():
    # 0 > 0 é falso -> segue para o laço
    assert will_it_fly([], 0) is True


def test_r1_w_zero_com_elemento_zero_retorna_true():
    assert will_it_fly([0], 0) is True


def test_r1_w_zero_com_elemento_positivo_retorna_false():
    assert will_it_fly([1], 0) is False


def test_r1_w_negativo_com_lista_vazia_retorna_false():
    # sum([]) == 0 > -1 -> retorna False no ramo da soma
    assert will_it_fly([], -1) is False


def test_r1_elementos_negativos_palindromo_soma_dentro_do_limite_retorna_true():
    assert will_it_fly([-1, -2, -1], 0) is True  # soma -4 <= 0


def test_r1_elementos_negativos_nao_palindromo_retorna_false():
    assert will_it_fly([-1, -2], 0) is False


def test_r1_elementos_com_zero_palindromo_retorna_true():
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_soma_cancelada_por_negativos_retorna_true_se_palindromo():
    # soma 0 <= 0, palíndromo [2,-2,2]? soma = 2, use [1,-2,1]: soma 0
    assert will_it_fly([1, -2, 1], 0) is True


def test_r1_w_grande_lista_grande_palindromo_retorna_true():
    q = list(range(1, 501)) + list(range(500, 0, -1))
    assert will_it_fly(q, sum(q)) is True




# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_q_none_levanta_type_error():
    # sum(None) levanta TypeError; comportamento atual é propagar a exceção
    with pytest.raises(TypeError):
        will_it_fly(None, 5)


def test_r1_entrada_invalida_w_none_levanta_type_error():
    # sum(q) > None levanta TypeError em Python 3
    with pytest.raises(TypeError):
        will_it_fly([1, 1], None)


def test_r1_entrada_invalida_elementos_nao_numericos_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly(["a", "b"], 10)


def test_r1_entrada_invalida_q_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly(5, 10)


def test_r1_entrada_invalida_w_string_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly([1, 1], "10")


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import will_it_fly


def test_r1_palindromo_impar_com_elemento_central_unico_retorna_true():
    # Elemento central não tem par; laço deve tratá-lo sem reprovar
    assert will_it_fly([1, 9, 1], 100) is True


def test_r1_palindromo_impar_longo_com_centro_diferente_retorna_true():
    assert will_it_fly([4, 5, 6, 99, 6, 5, 4], 1000) is True


def test_r1_palindromo_impar_com_divergencia_proxima_ao_centro_retorna_false():
    # Divergência no par mais interno de uma lista ímpar
    assert will_it_fly([1, 2, 9, 3, 1], 100) is False


def test_r1_palindromo_par_com_divergencia_no_par_central_retorna_false():
    assert will_it_fly([1, 2, 3, 4, 2, 1], 100) is False


def test_r1_tres_elementos_extremos_diferentes_com_centro_igual_retorna_false():
    assert will_it_fly([1, 5, 2], 100) is False


def test_r1_lista_ima_palindromo_soma_exatamente_w_retorna_true():
    assert will_it_fly([2, 7, 2], 11) is True


def test_r1_lista_ima_palindromo_soma_w_menos_um_retorna_false():
    assert will_it_fly([2, 7, 2], 10) is False
