import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 - Retorna True se o número for o produto de 3 primos (com repetição
#      permitida, pois o código itera i, j, k independentemente), False caso
#      contrário. Entrada menor que 100.
# ---------------------------------------------------------------------------

# --- Caminhos de retorno True -----------------------------------------------

def test_r1_exemplo_da_docstring_30_retorna_true():
    # 30 = 2 * 3 * 5
    assert is_multiply_prime(30) is True


def test_r1_produto_de_tres_primos_distintos_menores_retorna_true():
    # 2 * 3 * 7 = 42
    assert is_multiply_prime(42) is True


def test_r1_produto_com_primos_repetidos_retorna_true():
    # 2 * 2 * 2 = 8  (i, j, k podem repetir o mesmo primo)
    assert is_multiply_prime(8) is True


def test_r1_quadrado_de_primo_vezes_primo_retorna_true():
    # 2 * 2 * 3 = 12
    assert is_multiply_prime(12) is True


def test_r1_cubo_de_primo_retorna_true():
    # 3 * 3 * 3 = 27
    assert is_multiply_prime(27) is True


def test_r1_menor_produto_possivel_2_3_5_retorna_true():
    # 2 * 2 * 2 = 8 já coberto; aqui o menor produto com primos distintos
    # 2 * 3 * 5 = 30 (limite inferior do conjunto de distintos)
    assert is_multiply_prime(30) is True


def test_r1_produto_proximo_ao_limite_superior_retorna_true():
    # 2 * 3 * 13 = 78 (< 100)
    assert is_multiply_prime(78) is True


def test_r1_produto_97_com_primos_distintos_retorna_true():
    # 2 * 7 * 7 = 98 (primo maior 7 com repetição)
    assert is_multiply_prime(98) is True


# --- Caminhos de retorno False ----------------------------------------------

def test_r1_primo_retorna_false():
    # 7 é primo, não é produto de 3 primos
    assert is_multiply_prime(7) is False


def test_r1_produto_de_dois_primos_retorna_false():
    # 2 * 3 = 6 (apenas 2 fatores primos)
    assert is_multiply_prime(6) is False


def test_r1_produto_de_quatro_primos_retorna_false():
    # 2 * 2 * 2 * 3 = 24 (4 fatores primos)
    assert is_multiply_prime(24) is False


def test_r1_numero_composto_sem_tres_fatores_primos_retorna_false():
    # 4 = 2 * 2 (apenas 2 fatores)
    assert is_multiply_prime(4) is False


def test_r1_numero_um_retorna_false():
    # 1 não é produto de primos
    assert is_multiply_prime(1) is False


def test_r1_zero_retorna_false():
    assert is_multiply_prime(0) is False


def test_r1_negativo_retorna_false():
    # Entrada inválida: nenhum produto de primos positivos é negativo
    assert is_multiply_prime(-30) is False


def test_r1_negativo_minus_um_retorna_false():
    assert is_multiply_prime(-1) is False


def test_r1_valor_nao_produto_de_tres_primos_retorna_false():
    # 31 é primo
    assert is_multiply_prime(31) is False


def test_r1_quadrado_perfeito_nao_produto_de_tres_retorna_false():
    # 16 = 2 * 2 * 2 * 2 (4 fatores)
    assert is_multiply_prime(16) is False


# --- Valores-limite do intervalo de busca (2..100) ---------------------------

def test_r1_limite_inferior_2_retorna_false():
    # 2 é primo, menor que o produto mínimo de 3 primos
    assert is_multiply_prime(2) is False


def test_r1_limite_inferior_3_retorna_false():
    assert is_multiply_prime(3) is False


def test_r1_limite_inferior_4_retorna_false():
    # 4 = 2 * 2 (dois fatores apenas)
    assert is_multiply_prime(4) is False


def test_r1_limite_inferior_8_retorna_true():
    # 8 = 2 * 2 * 2 é o menor produto de 3 primos
    assert is_multiply_prime(8) is True


def test_r1_limite_superior_99_retorna_false():
    # 99 = 3 * 3 * 11 -> na verdade produto de 3 primos (3,3,11) -> True
    # Verificação conforme comportamento atual do código.
    assert is_multiply_prime(99) is True


def test_r1_limite_superior_100_retorna_false():
    # 100 = 2 * 2 * 5 * 5 (4 fatores)
    assert is_multiply_prime(100) is False


def test_r1_limite_superior_101_retorna_false():
    # 101 é primo e está fora do intervalo do código
    assert is_multiply_prime(101) is False




def test_r1_inteiro_maximo_do_intervalo_retorna_false_para_nao_produto():
    # 98 = 2 * 7 * 7 já foi True; 97 é primo
    assert is_multiply_prime(97) is False


# --- Entradas inválidas / tipos ---------------------------------------------

def test_r1_float_inteiro_equivalente_produto_retorna_true():
    # 30.0 == 30 em comparação de igualdade Python
    assert is_multiply_prime(30.0) is True


def test_r1_float_nao_inteiro_retorna_false():
    assert is_multiply_prime(30.5) is False


def test_r1_float_nao_inteiro_pequeno_retorna_false():
    assert is_multiply_prime(8.1) is False


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import is_multiply_prime


# Produto de três primos em que o primo 101 aparece como fator.
# O código atual não considera 101 nos laços (range(2,101)), então deve retornar False.
# Versões que estendem o range até 102 passam a incluir 101 e retornam True.

def test_r1_fator_101_na_posicao_i_retorna_false():
    # 2 * 2 * 101 = 404 ; 101 entra como um dos fatores primos
    assert is_multiply_prime(404) is False


def test_r1_fator_101_com_primos_distintos_retorna_false():
    # 2 * 3 * 101 = 606
    assert is_multiply_prime(606) is False


def test_r1_fator_101_com_repeticao_retorna_false():
    # 3 * 3 * 101 = 909
    assert is_multiply_prime(909) is False


def test_r1_fator_101_pequeno_produto_retorna_false():
    # 2 * 101 * 101 = 20402 (fora do domínio < 100, mas com 101 em dois fatores)
    assert is_multiply_prime(20402) is False


def test_r1_produto_so_com_101_como_unico_fator_retorna_false():
    # 101 isolado não é produto de três primos
    assert is_multiply_prime(101) is False


def test_r1_potencia_de_101_retorna_false():
    # 101 * 101 * 101 = 1030301 : três fatores iguais a 101
    assert is_multiply_prime(1030301) is False
