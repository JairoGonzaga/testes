import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Retorna True se a entrada for produto de exatamente 3 primos
#      (com repetição permitida), e False caso contrário. Entrada < 100.
# ---------------------------------------------------------------------------

# Casos verdadeiros: produtos de 3 primos (com e sem repetição)
@pytest.mark.parametrize("valor", [
    8,     # 2*2*2
    12,    # 2*2*3
    18,    # 2*3*3
    20,    # 2*2*5
    27,    # 3*3*3
    28,    # 2*2*7
    30,    # 2*3*5 (exemplo da docstring)
    42,    # 2*3*7
    45,    # 3*3*5
    50,    # 2*5*5
    52,    # 2*2*13
    63,    # 3*3*7
    70,    # 2*5*7
    75,    # 3*5*5
    98,    # 2*7*7
])
def test_r1_true_para_produto_de_3_primos(valor):
    assert is_multiply_prime(valor) is True


# Casos falsos: números que não são produto de exatamente 3 primos


# ---------------------------------------------------------------------------
# R1 — Valores-limite do intervalo de entrada (a < 100)
# ---------------------------------------------------------------------------



def test_r1_limite_superior_98_true():
    # 98 = 2*7*7, último valor verdadeiro antes do limite
    assert is_multiply_prime(98) is True


def test_r1_limite_inferior_zero_false():
    assert is_multiply_prime(0) is False


def test_r1_limite_inferior_um_false():
    assert is_multiply_prime(1) is False


def test_r1_limite_inferior_dois_false():
    # Menor primo, não é produto de 3 primos
    assert is_multiply_prime(2) is False


def test_r1_menor_produto_de_3_primos_true():
    # Menor produto possível de 3 primos é 2*2*2 = 8
    assert is_multiply_prime(8) is True


# ---------------------------------------------------------------------------
# R1 — Valores-limite de cada laço (primos até 100) e do if not is_prime
# ---------------------------------------------------------------------------

def test_r1_fator_maximo_primo_97_nao_produz_true_sozinho():
    # 97 é o maior primo <= 100; sozinho não é produto de 3 primos
    assert is_multiply_prime(97) is False




def test_r1_produto_perto_do_limite_de_laco_true():
    # 2*2*23 = 92: fator 23 (primo) dentro do laço
    assert is_multiply_prime(92) is True


def test_r1_produto_com_fator_composto_false():
    # 4*4*4 = 64: fator 4 não é primo, portanto False
    assert is_multiply_prime(64) is False


def test_r1_produto_com_fator_1_false():
    # 1 não é primo; 1*2*3 = 6 não deve ser reconhecido
    assert is_multiply_prime(6) is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / não inteiras (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_false():
    assert is_multiply_prime(-30) is False


def test_r1_entrada_negativa_pequena_false():
    assert is_multiply_prime(-1) is False


def test_r1_entrada_float_inteira_nao_reconhecida():
    # 30.0 == 30, mas a comparação i*j*k == a com float ainda é True;
    # fixamos o comportamento observado do código atual.
    assert is_multiply_prime(30.0) is True


def test_r1_entrada_float_nao_inteira_false():
    assert is_multiply_prime(30.5) is False


def test_r1_entrada_grande_acima_do_limite_false():
    # Acima de 100 o código ainda pode retornar True se o produto existir
    # no intervalo de busca (2..100); 100 não é produto de 3 primos.
    assert is_multiply_prime(100) is False


def test_r1_entrada_muito_grande_false():
    assert is_multiply_prime(1000) is False
