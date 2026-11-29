import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 — Retorna True somente se q for palindrômica E sum(q) <= w
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_desbalanceado_com_soma_dentro_do_limite():
    # 1+2 = 3 <= 5, mas [1, 2] não é palíndromo
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_palindromo_com_soma_acima_do_limite():
    # [3, 2, 3] é palíndromo, mas soma 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_palindromo_com_soma_dentro_do_limite():
    # [3, 2, 3] é palíndromo, soma 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_limite():
    # [3] é palíndromo, soma 3 <= 5
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 — Caminho do if sum(q) > w (retorno precoce False)
# ---------------------------------------------------------------------------

def test_r1_soma_estritamente_maior_que_w_retorna_false():
    # palíndromo, soma 6 > 5
    assert will_it_fly([3, 3], 5) is False


def test_r1_soma_igual_a_w_nao_dispara_retorno_precoce():
    # palíndromo, soma 6 == 6 -> não é > w, segue para verificação de palíndromo
    assert will_it_fly([3, 3], 6) is True


def test_r1_soma_um_abaixo_de_w_retorna_true():
    # palíndromo, soma 6 < 7
    assert will_it_fly([3, 3], 7) is True


def test_r1_soma_um_acima_de_w_retorna_false():
    # palíndromo, soma 6 == w + 1 com w = 5
    assert will_it_fly([3, 3], 5) is False


# ---------------------------------------------------------------------------
# R1 — Caminho do while i<j com q[i] != q[j] (retorno False)
# ---------------------------------------------------------------------------

def test_r1_nao_palindromo_com_soma_dentro_do_limite_retorna_false():
    assert will_it_fly([1, 2, 3], 100) is False


def test_r1_nao_palindromo_com_dois_elementos_diferentes():
    assert will_it_fly([1, 2], 100) is False


def test_r1_diferenca_apenas_no_primeiro_par_externo():
    # [1, 2, 2] : q[0]=1 != q[2]=2
    assert will_it_fly([1, 2, 2], 100) is False


def test_r1_diferenca_apenas_no_segundo_par_interno():
    # [2, 1, 3, 2]: q[0]==q[3]=2, q[1]=1 != q[2]=3
    assert will_it_fly([2, 1, 3, 2], 100) is False


# ---------------------------------------------------------------------------
# R1 — Caminho do while que termina sem falha (retorno True)
# ---------------------------------------------------------------------------

def test_r1_palindromo_de_comprimento_par_retorna_true():
    assert will_it_fly([1, 2, 2, 1], 100) is True


def test_r1_palindromo_de_comprimento_impar_retorna_true():
    assert will_it_fly([1, 2, 1], 100) is True


def test_r1_palindromo_de_comprimento_tres_com_elementos_iguais():
    assert will_it_fly([5, 5, 5], 100) is True


# ---------------------------------------------------------------------------
# R1 — Laço while não executa (lista vazia e unitária)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_com_w_zero_retorna_true():
    # sum([]) = 0 <= 0; i=0, j=-1, while 0<-1 é falso -> True
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_w_positivo_retorna_true():
    assert will_it_fly([], 10) is True


def test_r1_lista_vazia_com_w_negativo_retorna_false():
    # sum([]) = 0 > -1 -> False antes do laço
    assert will_it_fly([], -1) is False


def test_r1_elemento_unico_com_w_igual_ao_elemento():
    assert will_it_fly([4], 4) is True


def test_r1_elemento_unico_com_w_menor_que_elemento():
    assert will_it_fly([4], 3) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de w e de elementos
# ---------------------------------------------------------------------------

def test_r1_w_zero_com_lista_de_zeros_retorna_true():
    assert will_it_fly([0, 0], 0) is True


def test_r1_w_zero_com_elemento_positivo_retorna_false():
    assert will_it_fly([1], 0) is False


def test_r1_w_negativo_com_lista_de_zeros_retorna_false():
    # sum = 0 > -1
    assert will_it_fly([0, 0], -1) is False


def test_r1_elementos_negativos_palindromo_dentro_do_limite():
    # [-1, 2, -1] palíndromo, soma 0 <= 0
    assert will_it_fly([-1, 2, -1], 0) is True


def test_r1_elementos_negativos_palindromo_soma_negativa_com_w_menor():
    # [-2, -2] palíndromo, soma -4 <= -5? não -> False
    assert will_it_fly([-2, -2], -5) is False


def test_r1_elementos_negativos_palindromo_soma_negativa_com_w_maior():
    assert will_it_fly([-2, -2], -3) is True


def test_r1_elementos_negativos_nao_palindromo():
    assert will_it_fly([-1, -2], 100) is False


# ---------------------------------------------------------------------------
# R1 — Tipos e comportamento com entradas não usuais
# ---------------------------------------------------------------------------

def test_r1_retorno_e_booleano_verdadeiro():
    assert will_it_fly([1], 1) is True


def test_r1_retorno_e_booleano_falso():
    assert will_it_fly([1, 2], 10) is False


def test_r1_tupla_palindromo_aceita_e_retorna_true():
    # sum e indexação funcionam com tupla
    assert will_it_fly((1, 2, 1), 10) is True


def test_r1_tupla_nao_palindromo_retorna_false():
    assert will_it_fly((1, 2), 10) is False


def test_r1_string_palindromo_com_soma_nao_numerica_levanta_erro():
    # sum("aba") gera TypeError (str + int)
    with pytest.raises(TypeError):
        will_it_fly("aba", 10)


def test_r1_w_none_com_lista_levanta_erro():
    # comparação int > None gera TypeError
    with pytest.raises(TypeError):
        will_it_fly([1, 1], None)


def test_r1_q_none_levanta_erro():
    with pytest.raises(TypeError):
        will_it_fly(None, 10)


def test_r1_elemento_nao_numerico_levanta_erro():
    with pytest.raises(TypeError):
        will_it_fly(["a", 1], 10)
