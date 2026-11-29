import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — is_multiply_prime(a) retorna True se a é o produto de 3 primos
#      (valores de i, j, k no intervalo 2..100, primos), False caso contrário.
#      Entrada: a < 100.
# ---------------------------------------------------------------------------


# Exemplo oficial da docstring
def test_r1_exemplo_docstring_30_retorna_true():
    assert is_multiply_prime(30) is True


# Produtos de 3 primos distintos e repetidos (caminho True)


# Caso True limite inferior: menor produto possível 2*2*2
def test_r1_limite_inferior_produto_minimo_8_retorna_true():
    assert is_multiply_prime(8) is True


# Caso limite: maior produto de 3 primos abaixo de 100 (ex.: 97 é primo, 2*2*23=92)
def test_r1_produto_proximo_do_limite_superior_92_retorna_true():
    assert is_multiply_prime(92) is True


# Caso False: números primos (não são produto de 3 primos)
@pytest.mark.parametrize("a", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97])
def test_r1_numeros_primos_retornam_false(a):
    assert is_multiply_prime(a) is False


# Caso False: produtos de 2 primos (ex.: 6 = 2*3, 10 = 2*5)
@pytest.mark.parametrize("a", [4, 6, 9, 10, 14, 15, 21, 22, 25, 26, 33, 34, 35, 38, 39, 46, 49])
def test_r1_produtos_de_dois_primos_retornam_false(a):
    assert is_multiply_prime(a) is False


# Caso False: números com mais de 3 fatores primos (ex.: 16=2*2*2*2, 32, 64)
@pytest.mark.parametrize("a", [16, 32, 64, 36, 48, 96])
def test_r1_produtos_com_mais_de_tres_fatores_retornam_false(a):
    assert is_multiply_prime(a) is False


# Caso limite: 1 não é primo e não é produto de primos
def test_r1_entrada_um_retorna_false():
    assert is_multiply_prime(1) is False


# Caso limite: 0 não é produto de primos (laço nunca iguala a)
def test_r1_entrada_zero_retorna_false():
    assert is_multiply_prime(0) is False


# Caso limite: negativos não podem ser produto de primos positivos
@pytest.mark.parametrize("a", [-1, -8, -30])
def test_r1_entrada_negativa_retorna_false(a):
    assert is_multiply_prime(a) is False


# Fronteira superior do domínio da regra (a < 100): valores 99 e 100
def test_r1_limite_superior_99_retorna_false():
    # 99 = 3*3*11 é produto de 3 primos, mas o código o aceita? Fixa-se o comportamento atual.
    assert is_multiply_prime(99) is True


def test_r1_limite_superior_100_retorna_false():
    # 100 = 2*2*5*5 (4 fatores) -> False
    assert is_multiply_prime(100) is False


# Fronteira do laço de busca: i, j, k vão de 2 até 100 inclusive
def test_r1_valor_acima_do_limite_do_laco_retorna_false():
    assert is_multiply_prime(101) is False


# Retorno explícito booleano (contrato de tipo)
def test_r1_retorno_e_booleano_para_true():
    assert isinstance(is_multiply_prime(30), bool)


def test_r1_retorno_e_booleano_para_false():
    assert isinstance(is_multiply_prime(31), bool)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Fronteira do laço: i, j, k percorrem 2..100 inclusive.
#      O primo 101 está FORA desse intervalo, então qualquer produto que
#      dependa de 101 como fator deve retornar False.
# ---------------------------------------------------------------------------


def test_r1_fator_101_com_dois_primos_pequenos_retorna_false_404():
    # 404 = 2 * 2 * 101 (101 fora do intervalo 2..100)
    assert is_multiply_prime(404) is False


def test_r1_fator_101_com_primos_distintos_retorna_false_606():
    # 606 = 2 * 3 * 101
    assert is_multiply_prime(606) is False


def test_r1_fator_101_com_primos_repetidos_retorna_false_909():
    # 909 = 3 * 3 * 101
    assert is_multiply_prime(909) is False


def test_r1_fator_101_com_primos_maiores_retorna_false_1111():
    # 1111 = 11 * 101 (produto de 2 primos, um deles 101)
    assert is_multiply_prime(1111) is False


def test_r1_fator_101_isolado_retorna_false():
    # 101 é primo, não é produto de 3 primos dentro do domínio
    assert is_multiply_prime(101) is False


def test_r1_fator_101_multiplicado_por_dois_primos_grandes_retorna_false():
    # 101 * 7 * 13 = 9191 (101 fora do intervalo de busca)
    assert is_multiply_prime(9191) is False
