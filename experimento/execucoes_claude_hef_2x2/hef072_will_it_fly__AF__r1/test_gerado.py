import pytest
from alvo import will_it_fly


# R1 - Retorna True somente quando q é balanceado (palíndromo) E soma(q) <= w.

# --- Exemplos da docstring ---

def test_r1_exemplo_desbalanceado_soma_dentro_do_limite():
    # 1+2 está abaixo do peso máximo, mas a lista não é palíndromo.
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_balanceado_soma_acima_do_limite():
    # Palíndromo, porém 3+2+3 = 8 > 1.
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_balanceado_soma_dentro_do_limite():
    # Palíndromo e 3+2+3 = 8 <= 9.
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_limite():
    # Lista de um elemento é palíndromo e 3 <= 5.
    assert will_it_fly([3], 5) is True


# --- Fronteira de peso: soma == w (limite inclusivo) ---

def test_r1_soma_igual_ao_peso_maximo_retorna_true():
    # Palíndromo com soma exatamente igual a w ("menor ou igual").
    assert will_it_fly([3, 2, 3], 8) is True


def test_r1_soma_uma_unidade_acima_do_peso_maximo_retorna_false():
    # Palíndromo com soma = w + 1.
    assert will_it_fly([3, 2, 3], 7) is False


# --- Balanceamento ---

def test_r1_lista_vazia_e_palindromo_soma_zero():
    # Lista vazia é um palíndromo com soma 0 <= w (quando w >= 0).
    assert will_it_fly([], 0) is True


def test_r1_palindromo_par_dentro_do_limite():
    # [1, 1] é palíndromo; soma 2 <= 2.
    assert will_it_fly([1, 1], 2) is True


def test_r1_nao_palindromo_com_soma_dentro_do_limite_retorna_false():
    # Ordem invertida quebra o balanceamento, mesmo com soma menor que w.
    assert will_it_fly([2, 1, 3], 100) is False


def test_r1_nao_palindromo_mesmos_elementos_de_palindromo():
    # Mesmos elementos de [1, 2, 1], mas em ordem não palindrômica.
    assert will_it_fly([1, 1, 2], 100) is False


def test_r1_palindromo_com_elementos_repetidos_dentro_do_limite():
    # [5, 5, 5, 5] é palíndromo; soma 20 <= 20.
    assert will_it_fly([5, 5, 5, 5], 20) is True


# --- Peso zero e elementos negativos/zero ---

def test_r1_palindromo_com_soma_zero_e_peso_zero_retorna_true():
    # Soma 0 <= w = 0.
    assert will_it_fly([0], 0) is True


def test_r1_palindromo_com_soma_positiva_e_peso_zero_retorna_false():
    # Soma 3 > w = 0.
    assert will_it_fly([3], 0) is False


def test_r1_palindromo_com_elemento_zero_dentro_do_limite():
    # Soma 0 + 0 + 0 = 0 <= 1.
    assert will_it_fly([0, 0, 0], 1) is True


def test_r1_palindromo_com_soma_negativa_dentro_do_limite():
    # Soma -2 <= 0; palíndromo.
    assert will_it_fly([-1, 0, -1], 0) is True


def test_r1_palindromo_com_soma_negativa_e_peso_negativo_mais_restritivo():
    # Soma -2 <= -3 é falso.
    assert will_it_fly([-1, 0, -1], -3) is False


def test_r1_nao_palindromo_com_soma_negativa_retorna_false():
    # Desbalanceado, mesmo com soma menor que w.
    assert will_it_fly([-1, -2], 0) is False
