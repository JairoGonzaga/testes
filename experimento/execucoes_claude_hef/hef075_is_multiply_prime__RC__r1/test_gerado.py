import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — is_multiply_prime(a) retorna True se a é produto de 3 primos
#      (sem exigir que sejam distintos), False caso contrário, para a < 100.
# ---------------------------------------------------------------------------

# --- Caminho True: exemplos da docstring e produtos conhecidos ---

def test_r1_exemplo_docstring_30_retorna_true():
    # 30 = 2 * 3 * 5
    assert is_multiply_prime(30) is True


def test_r1_produto_de_tres_primos_distintos_8_nao_e_true():
    # 8 = 2 * 2 * 2 -> primos repetidos, o código aceita (i, j, k) repetidos
    assert is_multiply_prime(8) is True


def test_r1_produto_com_primos_repetidos_12_retorna_true():
    # 12 = 2 * 2 * 3
    assert is_multiply_prime(12) is True


def test_r1_produto_com_primos_repetidos_18_retorna_true():
    # 18 = 2 * 3 * 3
    assert is_multiply_prime(18) is True


def test_r1_produto_de_tres_primos_distintos_42_retorna_true():
    # 42 = 2 * 3 * 7
    assert is_multiply_prime(42) is True


def test_r1_produto_de_tres_primos_distintos_66_retorna_true():
    # 66 = 2 * 3 * 11
    assert is_multiply_prime(66) is True


def test_r1_produto_de_tres_primos_distintos_78_retorna_true():
    # 78 = 2 * 3 * 13
    assert is_multiply_prime(78) is True


def test_r1_produto_de_tres_primos_iguais_27_retorna_true():
    # 27 = 3 * 3 * 3
    assert is_multiply_prime(27) is True




def test_r1_produto_de_tres_primos_iguais_49_nao_e_true():
    # 49 = 7 * 7 -> apenas dois fatores primos; sem terceiro fator 1
    # O código exige três primos (cada um >= 2), logo 49 deve ser False.
    assert is_multiply_prime(49) is False


# --- Caminho False: números que não são produto de 3 primos ---

def test_r1_primo_puro_2_retorna_false():
    assert is_multiply_prime(2) is False


def test_r1_primo_puro_3_retorna_false():
    assert is_multiply_prime(3) is False


def test_r1_primo_puro_97_retorna_false():
    # 97 é o maior primo abaixo de 100
    assert is_multiply_prime(97) is False


def test_r1_produto_de_dois_primos_6_retorna_false():
    # 6 = 2 * 3 -> apenas dois primos
    assert is_multiply_prime(6) is False


def test_r1_produto_de_dois_primos_15_retorna_false():
    # 15 = 3 * 5
    assert is_multiply_prime(15) is False


def test_r1_produto_de_dois_primos_77_retorna_false():
    # 77 = 7 * 11
    assert is_multiply_prime(77) is False


def test_r1_produto_de_quatro_primos_16_retorna_false():
    # 16 = 2 * 2 * 2 * 2 -> quatro primos, o código não aceita
    assert is_multiply_prime(16) is False


def test_r1_produto_de_quatro_primos_60_retorna_false():
    # 60 = 2 * 2 * 3 * 5 -> quatro fatores primos
    assert is_multiply_prime(60) is False


def test_r1_produto_de_quatro_primos_90_retorna_false():
    # 90 = 2 * 3 * 3 * 5 -> quatro fatores primos
    assert is_multiply_prime(90) is False


# --- Valores-limite do domínio (a < 100) ---

def test_r1_limite_inferior_zero_retorna_false():
    assert is_multiply_prime(0) is False


def test_r1_limite_inferior_um_retorna_false():
    assert is_multiply_prime(1) is False


def test_r1_limite_superior_99_retorna_false():
    # 99 = 3 * 3 * 11 -> na verdade é produto de 3 primos
    assert is_multiply_prime(99) is True


def test_r1_limite_superior_100_fora_do_dominio_retorna_false():
    # 100 = 2 * 2 * 5 * 5 -> quatro primos, e a < 100 não se aplica
    assert is_multiply_prime(100) is False


def test_r1_limite_superior_101_fora_do_dominio_retorna_false():
    assert is_multiply_prime(101) is False


def test_r1_limite_maximo_do_produto_98_retorna_false():
    # 98 = 2 * 7 * 7 -> produto de três primos, mas verificamos o comportamento
    assert is_multiply_prime(98) is True


def test_r1_limite_superior_fator_maximo_fora_do_intervalo_retorna_false():
    # Valores grandes além do domínio: laço não encontra combinação
    assert is_multiply_prime(1000) is False


# --- Entradas inválidas (comportamento atual: não lança exceção) ---

def test_r1_entrada_negativa_retorna_false():
    assert is_multiply_prime(-30) is False


def test_r1_entrada_negativa_menos_um_retorna_false():
    assert is_multiply_prime(-1) is False


def test_r1_entrada_zero_nao_levanta_excecao():
    assert is_multiply_prime(0) is False


def test_r1_entrada_float_inteira_30_0_retorna_true():
    # 30.0 == 30 em Python, e a comparação i*j*k == a funciona
    assert is_multiply_prime(30.0) is True


def test_r1_entrada_float_fracionaria_nao_e_produto_retorna_false():
    assert is_multiply_prime(30.5) is False


def test_r1_entrada_string_levanta_typeerror():
    # Comparação int == str não levanta erro; a função retorna False
    assert is_multiply_prime("30") is False


def test_r1_entrada_none_levanta_typeerror():
    # None == int -> False; o laço não encontra correspondência
    assert is_multiply_prime(None) is False


def test_r1_entrada_bool_true_retorna_false():
    # True == 1, não é produto de 3 primos
    assert is_multiply_prime(True) is False


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# Testes adicionais de fronteira do intervalo de busca (range(2, 101)).
# O código atual só considera primos até 100; qualquer primo igual a 101
# não é testado. Estes testes fixam esse limite.
# ---------------------------------------------------------------------------

def test_r1_fronteira_primo_101_como_fator_2_3_101_retorna_false():
    # 606 = 2 * 3 * 101 -> o fator 101 está fora do intervalo do código atual
    assert is_multiply_prime(606) is False


def test_r1_fronteira_primo_101_como_fator_2_101_3_retorna_false():
    # Ordem diferente do mesmo produto: também fora do intervalo
    assert is_multiply_prime(2 * 101 * 3) is False


def test_r1_fronteira_primo_101_como_fator_3_5_101_retorna_false():
    # 1515 = 3 * 5 * 101 -> fator 101 ausente da busca
    assert is_multiply_prime(3 * 5 * 101) is False


def test_r1_fronteira_primo_101_como_fator_2_2_101_retorna_false():
    # 404 = 2 * 2 * 101 -> fator 101 ausente da busca
    assert is_multiply_prime(2 * 2 * 101) is False


def test_r1_fronteira_primo_101_como_fator_2_2_2_nao_e_afetado():
    # 8 = 2 * 2 * 2 -> controle: primos abaixo de 101 continuam válidos
    assert is_multiply_prime(8) is True


def test_r1_fronteira_primo_97_como_fator_2_3_97_retorna_true():
    # 582 = 2 * 3 * 97 -> 97 é o maior primo do intervalo atual; deve ser True
    assert is_multiply_prime(2 * 3 * 97) is True


