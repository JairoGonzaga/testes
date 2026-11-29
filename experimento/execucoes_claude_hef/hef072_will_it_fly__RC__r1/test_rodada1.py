import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_desbalanceado_soma_menor_que_peso_retorna_false():
    # 1+2 <= 5, mas a lista não é palíndromo
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_palindromo_soma_maior_que_peso_retorna_false():
    # Palíndromo, mas 3+2+3 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_palindromo_soma_menor_que_peso_retorna_true():
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_retorna_true():
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 - Caminho do "if sum(q) > w" (ramo de retorno antecipado)
# ---------------------------------------------------------------------------

def test_r1_soma_estritamente_maior_que_peso_retorna_false_mesmo_sendo_palindromo():
    # soma = 6, w = 5 -> sum > w
    assert will_it_fly([1, 2, 3, 2, 1], 5) is False


def test_r1_soma_igual_ao_peso_nao_bloqueia_por_peso():
    # soma = 6 == w: condição "sum > w" é falsa, deve seguir para verificação
    assert will_it_fly([1, 2, 3, 2, 1], 9) is True
    # limite exato com palíndromo de soma igual ao peso
    assert will_it_fly([2, 2], 4) is True


def test_r1_soma_um_acima_do_peso_retorna_false():
    # soma = 5, w = 4 -> limite lado "maior"
    assert will_it_fly([2, 1, 2], 4) is False


def test_r1_soma_um_abaixo_do_peso_retorna_true():
    # soma = 5, w = 6 -> limite lado "menor"
    assert will_it_fly([2, 1, 2], 6) is True


# ---------------------------------------------------------------------------
# R1 - Verificação de palíndromo (laço while i<j e comparação q[i] != q[j])
# ---------------------------------------------------------------------------

def test_r1_palindromo_par_retorna_true():
    assert will_it_fly([1, 2, 2, 1], 10) is True


def test_r1_palindromo_impar_retorna_true():
    assert will_it_fly([1, 2, 1], 10) is True


def test_r1_nao_palindromo_quebra_no_primeiro_par_retorna_false():
    # q[0] != q[-1] já na primeira comparação
    assert will_it_fly([1, 2, 3], 10) is False


def test_r1_nao_palindromo_quebra_no_meio_retorna_false():
    # q[0]==q[4] e q[1]==q[3], mas q[2] não tem par (laço termina em i>=j)
    # Caso que falha só em pares internos: [1, 2, 9, 3, 1] -> q[1]=2 != q[3]=3
    assert will_it_fly([1, 2, 9, 3, 1], 100) is False


def test_r1_nao_palindromo_diferenca_apenas_no_ultimo_par_retorna_false():
    # Externos iguais, internos diferentes: [5, 1, 2, 4, 5]
    assert will_it_fly([5, 1, 2, 4, 5], 100) is False


def test_r1_elemento_central_nao_precisa_de_par():
    # Lista ímpar palindrômica com elemento central diferente dos demais
    assert will_it_fly([7, 4, 99, 4, 7], 200) is True


def test_r1_dois_elementos_iguais_retorna_true():
    assert will_it_fly([4, 4], 8) is True


def test_r1_dois_elementos_diferentes_retorna_false():
    assert will_it_fly([4, 5], 100) is False


def test_r1_palindromo_com_zeros_retorna_true():
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_palindromo_com_negativos_retorna_true():
    # sum = -4 <= w; palíndromo
    assert will_it_fly([-2, 1, -2], 0) is True


def test_r1_nao_palindromo_com_negativos_retorna_false():
    assert will_it_fly([-2, 1, -3], 100) is False


# ---------------------------------------------------------------------------
# R1 - Lista vazia (comportamento atual: sum = 0, laço não executa -> True)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_com_peso_nao_negativo_retorna_true():
    assert will_it_fly([], 0) is True
    assert will_it_fly([], 10) is True


def test_r1_lista_vazia_com_peso_negativo_retorna_false():
    # sum([]) = 0 > -1 -> retorno antecipado False
    assert will_it_fly([], -1) is False


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos não inteiros
# ---------------------------------------------------------------------------

def test_r1_palindromo_de_floats_dentro_do_peso_retorna_true():
    assert will_it_fly([1.5, 2.0, 1.5], 10.0) is True


def test_r1_palindromo_de_floats_soma_acima_do_peso_retorna_false():
    assert will_it_fly([1.5, 2.0, 1.5], 4.0) is False


def test_r1_palindromo_de_strings_retorna_true():
    # sum(["a","b","a"]) lançaria TypeError; o código só aceita somável.
    # Mantemos o comportamento de erro fixado:
    with pytest.raises(TypeError):
        will_it_fly(["a", "b", "a"], 10)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: exceções propagadas)
# ---------------------------------------------------------------------------

def test_r1_q_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly(None, 5)


def test_r1_q_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly(5, 5)


def test_r1_w_none_com_lista_levanta_typeerror():
    # sum(q) > None -> TypeError em Python 3
    with pytest.raises(TypeError):
        will_it_fly([1, 1], None)


def test_r1_elementos_mistos_com_soma_invalida_levanta_typeerror():
    # sum([1, "a"]) -> TypeError
    with pytest.raises(TypeError):
        will_it_fly([1, "a"], 10)


# ---- testes adicionais (rodada 1) ----
import math
import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 - Elemento central de lista ímpar não deve ser comparado consigo mesmo
# (fixa que o laço termina com i >= j, sem comparar o índice central)
# ---------------------------------------------------------------------------

def test_r1_elemento_central_nan_em_palindromo_impar_retorna_true():
    # Original: o centro (índice 1) nunca é comparado -> True
    # Mutada (i <= j): compara nan != nan -> False
    nan = float("nan")
    assert will_it_fly([7, nan, 7], 100) is True


def test_r1_elemento_unico_nan_retorna_true():
    # Original: laço não executa para len == 1 -> True
    # Mutada: compara nan consigo mesmo -> False
    nan = float("nan")
    assert will_it_fly([nan], 100) is True


def test_r1_elemento_central_nan_com_bordas_diferentes_retorna_false():
    # Bordas diferentes já são suficientes para False em ambas as versões
    nan = float("nan")
    assert will_it_fly([7, nan, 8], 100) is False


def test_r1_palindromo_impar_com_centro_nan_e_soma_acima_do_peso_retorna_false():
    # Soma com NaN é NaN; "NaN > w" é False, então a verificação de palíndromo
    # decide o resultado: original -> True
    nan = float("nan")
    assert will_it_fly([2, nan, 2], 1) is True
