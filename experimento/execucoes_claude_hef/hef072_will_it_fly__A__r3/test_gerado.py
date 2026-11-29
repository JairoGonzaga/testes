import pytest
from alvo import will_it_fly


# R1 — Retorna True somente se q for balanceada (palíndromo) E soma(q) <= w.


# --- Exemplos da docstring ---

def test_r1_exemplo_desbalanceada_dentro_do_peso_retorna_false():
    # [1, 2] não é palíndromo, mesmo com soma (3) <= w (5)
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_balanceada_acima_do_peso_retorna_false():
    # [3, 2, 3] é palíndromo, mas soma (8) > w (1)
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_balanceada_dentro_do_peso_retorna_true():
    # [3, 2, 3] é palíndromo e soma (8) <= w (9)
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_lista_unitaria_retorna_true():
    # [3] é palíndromo e soma (3) <= w (5)
    assert will_it_fly([3], 5) is True


# --- Balanceamento (palíndromo) ---

def test_r1_lista_vazia_e_palindromo_com_soma_zero_retorna_true():
    # Lista vazia: palíndromo, soma 0 <= w
    assert will_it_fly([], 0) is True


def test_r1_palindromo_par_dentro_do_peso_retorna_true():
    assert will_it_fly([1, 1], 2) is True


def test_r1_nao_palindromo_com_simetria_de_soma_retorna_false():
    # Mesma soma e mesmos elementos, mas ordem não simétrica
    assert will_it_fly([1, 2, 3], 100) is False


def test_r1_nao_palindromo_so_no_ultimo_elemento_retorna_false():
    assert will_it_fly([2, 2, 3], 100) is False


# --- Limite de peso (fronteira: soma == w deve ser aceita) ---

def test_r1_soma_igual_ao_peso_maximo_retorna_true():
    # Fronteira: soma == w, balanceada
    assert will_it_fly([2, 4, 2], 8) is True


def test_r1_soma_uma_unidade_acima_do_peso_retorna_false():
    # Fronteira: soma == w + 1, balanceada
    assert will_it_fly([2, 4, 2], 7) is False


def test_r1_soma_uma_unidade_abaixo_do_peso_retorna_true():
    # Fronteira: soma == w - 1, balanceada
    assert will_it_fly([2, 4, 2], 9) is True


def test_r1_soma_zero_com_peso_zero_retorna_true():
    # Fronteira: soma == w == 0, balanceada
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_soma_positiva_com_peso_zero_retorna_false():
    assert will_it_fly([1, 1], 0) is False


def test_r1_palindromo_com_peso_negativo_retorna_false():
    # Soma (0) > w (-1)
    assert will_it_fly([1, -1, 1], -1) is False


# --- Desbalanceada e dentro do peso (ambas as condições precisam valer) ---

def test_r1_desbalanceada_com_peso_grande_retorna_false():
    assert will_it_fly([5, 1], 1000) is False
