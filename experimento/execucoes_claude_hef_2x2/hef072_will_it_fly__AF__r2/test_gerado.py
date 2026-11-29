import pytest
from alvo import will_it_fly


# R1 — Retorna True somente se q for palindromo (balanceado) E soma(q) <= w.


# --- Exemplos da docstring ---

def test_r1_exemplo_desbalanceado_mesmo_com_soma_baixa():
    # [1, 2] não é palíndromo, mesmo com soma 3 <= 5
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_balanceado_mas_soma_acima_do_peso():
    # [3, 2, 3] é palíndromo, mas soma 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_balanceado_e_soma_dentro_do_peso():
    # [3, 2, 3] é palíndromo e soma 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_peso():
    # [3] é palíndromo e soma 3 <= 5
    assert will_it_fly([3], 5) is True


# --- Fronteira da soma (soma == w deve ser aceita: "less than or equal") ---

def test_r1_soma_igual_ao_peso_maximo_retorna_true():
    # [2, 1, 2] é palíndromo, soma 5 == w 5
    assert will_it_fly([2, 1, 2], 5) is True


def test_r1_soma_uma_unidade_acima_do_peso_retorna_false():
    # [2, 1, 2] é palíndromo, soma 5 > w 4
    assert will_it_fly([2, 1, 2], 4) is False


# --- Palíndromos de tamanhos pares e ímpares ---

def test_r1_palindromo_de_tamanho_par_dentro_do_peso():
    # [1, 2, 2, 1] é palíndromo, soma 6 <= 6
    assert will_it_fly([1, 2, 2, 1], 6) is True


def test_r1_palindromo_de_tamanho_par_acima_do_peso():
    # [1, 2, 2, 1] é palíndromo, soma 6 > 5
    assert will_it_fly([1, 2, 2, 1], 5) is False


# --- Não-palíndromos (desbalanceados) ---

def test_r1_nao_palindromo_com_soma_muito_abaixo_do_peso():
    # [1, 2, 3] não é palíndromo; soma 6 <= 100
    assert will_it_fly([1, 2, 3], 100) is False


def test_r1_quase_palindromo_com_um_elemento_diferente():
    # [1, 2, 3, 1] não é palíndromo (último elemento difere do primeiro na ordem espelhada)
    assert will_it_fly([1, 2, 3, 1], 100) is False


def test_r1_desbalanceado_com_mesmos_elementos_em_ordem_diferente():
    # [2, 1, 2] é palíndromo, mas [2, 2, 1] não é
    assert will_it_fly([2, 2, 1], 100) is False


# --- Lista vazia (palíndromo trivial, soma 0) ---

def test_r1_lista_vazia_com_peso_nao_negativo_retorna_true():
    # lista vazia é palíndromo e soma 0 <= w
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_peso_positivo_retorna_true():
    assert will_it_fly([], 10) is True


# --- Elementos zero e peso zero ---

def test_r1_zeros_palindromo_com_peso_zero_retorna_true():
    # [0, 0, 0] é palíndromo, soma 0 <= 0
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_elemento_positivo_com_peso_zero_retorna_false():
    # [1] é palíndromo, mas soma 1 > 0
    assert will_it_fly([1], 0) is False


# --- Elementos negativos (soma pode ficar abaixo do peso) ---

def test_r1_palindromo_com_negativos_soma_dentro_do_peso():
    # [-1, 5, -1] é palíndromo, soma 3 <= 3
    assert will_it_fly([-1, 5, -1], 3) is True


def test_r1_palindromo_com_negativos_soma_acima_do_peso():
    # [-1, 5, -1] é palíndromo, soma 3 > 2
    assert will_it_fly([-1, 5, -1], 2) is False


# --- Entradas inválidas: as regras não definem o comportamento; não são testadas ---
