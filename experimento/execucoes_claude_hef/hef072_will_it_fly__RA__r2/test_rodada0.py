import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 — Retorna True somente se q é palindromo E sum(q) <= w
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_desbalanceado_soma_abaixo_do_peso_retorna_false():
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_palindromo_soma_acima_do_peso_retorna_false():
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_palindromo_soma_abaixo_do_peso_retorna_true():
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_retorna_true():
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 — caminho: if sum(q) > w  (valores-limite em torno de sum == w)
# ---------------------------------------------------------------------------

def test_r1_soma_igual_ao_peso_palindromo_retorna_true():
    # sum == w -> condição `sum > w` é falsa, deve seguir para verificação
    assert will_it_fly([3, 2, 3], 8) is True


def test_r1_soma_um_acima_do_peso_palindromo_retorna_false():
    # sum == w + 1 -> condição `sum > w` é verdadeira
    assert will_it_fly([3, 2, 3], 7) is False


def test_r1_soma_um_abaixo_do_peso_palindromo_retorna_true():
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_elemento_unico_soma_igual_ao_peso_retorna_true():
    assert will_it_fly([5], 5) is True


def test_r1_elemento_unico_soma_acima_do_peso_retorna_false():
    assert will_it_fly([5], 4) is False


# ---------------------------------------------------------------------------
# R1 — caminho: laço while i < j — verificação de palíndromo
# ---------------------------------------------------------------------------

def test_r1_palindromo_par_retorna_true():
    # tamanho par, laço percorre até i == j
    assert will_it_fly([1, 2, 2, 1], 100) is True


def test_r1_palindromo_impar_retorna_true():
    # tamanho ímpar, laço termina com i == j no elemento central
    assert will_it_fly([1, 2, 3, 2, 1], 100) is True


def test_r1_nao_palindromo_diferenca_no_primeiro_par_retorna_false():
    assert will_it_fly([1, 2, 3, 4], 100) is False


def test_r1_nao_palindromo_diferenca_no_ultimo_par_retorna_false():
    # primeiro par iguais, segundo par difere
    assert will_it_fly([1, 2, 3, 1, 4], 100) is False


def test_r1_nao_palindromo_diferenca_apenas_no_meio_nao_detectada_retorna_true():
    # diferença só entre o ponto central e ele mesmo é impossível;
    # este caso garante que apenas pares externos são comparados
    assert will_it_fly([7, 9, 7], 100) is True


def test_r1_dois_elementos_iguais_retorna_true():
    assert will_it_fly([4, 4], 8) is True


def test_r1_dois_elementos_diferentes_retorna_false():
    assert will_it_fly([1, 2], 100) is False


def test_r1_caminho_retorno_false_no_primeiro_par_diferente():
    # garante que o retorno precoce de False ocorre no laço
    assert will_it_fly([9, 1, 2, 3, 8], 100) is False


# ---------------------------------------------------------------------------
# R1 — retorno final True após laço completo
# ---------------------------------------------------------------------------

def test_r1_palindromo_longo_percorre_laco_inteiro_retorna_true():
    q = [1, 2, 3, 4, 5, 4, 3, 2, 1]
    assert will_it_fly(q, 100) is True


# ---------------------------------------------------------------------------
# R1 — entradas vazias e casos de borda
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_com_peso_nao_negativo_retorna_true():
    # sum([]) == 0 <= w; laço não executa (i=0, j=-1)
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_peso_positivo_retorna_true():
    assert will_it_fly([], 10) is True


def test_r1_lista_vazia_com_peso_negativo_retorna_false():
    # sum([]) == 0 > -1
    assert will_it_fly([], -1) is False


# ---------------------------------------------------------------------------
# R1 — elementos negativos e zero
# ---------------------------------------------------------------------------

def test_r1_elementos_negativos_palindromo_soma_dentro_do_peso_retorna_true():
    assert will_it_fly([-1, 0, -1], 0) is True


def test_r1_elementos_negativos_soma_acima_do_peso_retorna_false():
    # sum == -2 > -3
    assert will_it_fly([-1, 0, -1], -3) is False


def test_r1_zeros_palindromo_retorna_true():
    assert will_it_fly([0, 0, 0], 0) is True


# ---------------------------------------------------------------------------
# R1 — entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_none_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly(None, 5)


def test_r1_entrada_invalida_inteiro_em_vez_de_lista_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly(5, 5)


def test_r1_peso_none_com_lista_levanta_type_error():
    # sum(q) > None levanta TypeError em Python 3
    with pytest.raises(TypeError):
        will_it_fly([1, 2, 1], None)


def test_r1_lista_com_elementos_nao_comparaveis_levanta_type_error():
    # sum([1, "a"]) levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly([1, "a"], 10)
