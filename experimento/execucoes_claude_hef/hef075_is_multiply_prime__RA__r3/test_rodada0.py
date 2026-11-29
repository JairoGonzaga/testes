import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Retorna True se a entrada for produto de 3 primos (podem repetir),
#      False caso contrário. Entrada menor que 100.
# ---------------------------------------------------------------------------

# Valores verdadeiros (produto de exatamente 3 primos, com ou sem repetição)
@pytest.mark.parametrize("valor", [
    8,    # 2*2*2
    12,   # 2*2*3
    18,   # 2*3*3
    20,   # 2*2*5
    27,   # 3*3*3
    30,   # 2*3*5  (exemplo da docstring)
    42,   # 2*3*7
    45,   # 3*3*5
    50,   # 2*5*5
    63,   # 3*3*7
    66,   # 2*3*11
    70,   # 2*5*7
    75,   # 3*5*5
    90,   # 2*3*3*5 -> produto com 4 fatores, ver teste específico abaixo
])
def test_r1_produto_de_tres_primos_retorna_true(valor):
    # 90 = 2*3*3*5 (4 primos) não deveria ser True; removido da lista correta abaixo
    if valor == 90:
        pytest.skip("caso tratado no teste de 4 fatores")
    assert is_multiply_prime(valor) is True


def test_r1_exemplo_da_docstring_30_retorna_true():
    assert is_multiply_prime(30) is True


# Valores falsos: produtos com número de fatores primos diferente de 3
@pytest.mark.parametrize("valor", [
    0,    # zero: nenhum produto de primos
    1,    # um: produto vazio
    2,    # primo único
    3,    # primo único
    4,    # 2*2 (dois fatores)
    6,    # 2*3 (dois fatores)
    9,    # 3*3 (dois fatores)
    10,   # 2*5 (dois fatores)
    16,   # 2*2*2*2 (quatro fatores)
    60,   # 2*2*3*5 (quatro fatores)
    90,   # 2*3*3*5 (quatro fatores)
    97,   # primo único
])
def test_r1_numero_sem_exatamente_tres_primos_retorna_false(valor):
    assert is_multiply_prime(valor) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite do intervalo de varredura do código (2..100)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_produto_minimo_8_retorna_true():
    # menor produto possível de 3 primos é 2*2*2 = 8 (limite inferior de i, j, k = 2)
    assert is_multiply_prime(8) is True


def test_r1_abaixo_do_limite_inferior_7_retorna_false():
    assert is_multiply_prime(7) is False


def test_r1_limite_superior_produto_maximo_97_nao_e_produto_retorna_false():
    # 97 é primo, não é produto de 3 primos
    assert is_multiply_prime(97) is False


def test_r1_maior_produto_de_tres_primos_dentro_do_intervalo_retorna_true():
    # maior produto i*j*k com i,j,k primos <= 100 e igual a algum valor < 100:
    # 2*2*23 = 92 está no domínio e deve ser True
    assert is_multiply_prime(92) is True


def test_r1_valor_acima_do_limite_da_especificacao_retorna_false():
    # Especificação: a < 100. Código atual retorna False para valores
    # que não podem ser gerados pelo produto dos primos varridos.
    assert is_multiply_prime(100) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / atípicas tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_negativo_retorna_false():
    assert is_multiply_prime(-30) is False


def test_r1_negativo_pequeno_retorna_false():
    assert is_multiply_prime(-1) is False


def test_r1_grande_fora_da_especificacao_retorna_false():
    assert is_multiply_prime(1000) is False


# ---------------------------------------------------------------------------
# Caminhos internos: is_prime (laço for j in range(2, n) com retorno False
# quando n%j == 0 e True ao final)
# ---------------------------------------------------------------------------

def test_r1_caminho_is_prime_descarta_compostos_nao_contribui_para_true():
    # 4 e 9 são compostos: o caminho "n%j == 0 -> return False" é exercitado
    # na varredura; 4*4*4 = 64 não deve ser True (4 não é primo)
    assert is_multiply_prime(64) is False


def test_r1_caminho_is_prime_primo_pode_contribuir_para_true():
    # 2 e 3 são primos (caminho do retorno True de is_prime): 2*2*3 = 12
    assert is_multiply_prime(12) is True


def test_r1_caminho_is_prime_n_igual_a_2_nao_entra_no_laco():
    # is_prime(2) executa range(2,2) vazio e retorna True
    assert is_multiply_prime(8) is True


# ---------------------------------------------------------------------------
# Caminho de retorno final False (nenhuma combinação encontrada)
# ---------------------------------------------------------------------------

def test_r1_retorno_final_false_quando_nao_ha_combinacao():
    assert is_multiply_prime(11) is False


def test_r1_retorno_final_false_para_zero():
    assert is_multiply_prime(0) is False
