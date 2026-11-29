import pytest
from alvo import digits


# ---------------------------------------------------------------------------
# R1 — Produto dos dígitos ímpares; retorna 0 se todos forem pares.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_um_digito_impar():
    assert digits(1) == 1


def test_r1_exemplo_docstring_todos_pares_retorna_zero():
    assert digits(4) == 0


def test_r1_exemplo_docstring_multiplos_impares():
    assert digits(235) == 15


# Caminho: odd_count == 0 (if verdadeiro -> return 0)


def test_r1_zero_unico_digito_par_retorna_zero():
    assert digits(0) == 0


# Caminho: odd_count > 0 (else -> return product)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 1),
        (3, 3),
        (5, 5),
        (7, 7),
        (9, 9),
    ],
)
def test_r1_unico_digito_impar_retorna_o_proprio_digito(n, esperado):
    assert digits(n) == esperado


# Valores-limite do teste de paridade (int_digit % 2 == 1): 0 e 1 e 9
def test_r1_limite_digito_zero_nao_entra_no_produto():
    # 0 é par: não multiplica, não conta como ímpar
    assert digits(10) == 1
    assert digits(101) == 1


def test_r1_limite_digito_um_entra_no_produto_como_neutro():
    # 1 é ímpar, multiplicar por 1 não altera o produto
    assert digits(11) == 1
    assert digits(1357) == 105


def test_r1_limite_digito_nove_maior_digito_impar():
    assert digits(9) == 9
    assert digits(99) == 81
    assert digits(90) == 9


# Mistura de pares e ímpares (produto só dos ímpares)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (235, 15),   # 2 pares ignorado, 3*5
        (24, 0),     # 4 par, 2 par -> nenhum ímpar
        (13, 3),     # 1*3
        (2468, 0),   # só pares
        (2461, 1),   # 1 ímpar apenas (o 6 e o 4 e o 2 são pares)
        (1234, 3),   # 1*3
        (987654321, 945),  # 9*7*5*3*1
    ],
)
def test_r1_produto_somente_dos_impares(n, esperado):
    assert digits(n) == esperado


# Produto que pode crescer além de um dígito
def test_r1_produto_multiplos_impares_repetidos():
    assert digits(111) == 1
    assert digits(333) == 27
    assert digits(555) == 125
    assert digits(999) == 729


# Ordem dos dígitos não altera o produto
def test_r1_ordem_dos_digitos_nao_altera_resultado():
    assert digits(235) == digits(523) == digits(352) == 15


# Entradas com zero à esquerda não são possíveis em int; zero interno é par
def test_r1_zero_interno_nao_zera_produto_dos_impares():
    assert digits(303) == 9
    assert digits(105) == 5


# Entradas grandes
def test_r1_inteiro_grande_todos_pares_retorna_zero():
    assert digits(2 ** 10 * 0 + 2222222222222222222) == 0


def test_r1_inteiro_grande_produto_dos_impares():
    assert digits(1234567890123456789) == 1 * 3 * 5 * 7 * 9 * 1 * 3 * 5 * 7 * 9


# Entradas inválidas: o código converte str(n) e int(digit);
# negativos incluem o sinal '-' e falham em int('-').
@pytest.mark.parametrize("entrada", [-1, -235, -2])
def test_r1_entrada_negativa_levanta_value_error(entrada):
    with pytest.raises(ValueError):
        digits(entrada)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import digits


# ---------------------------------------------------------------------------
# R1 — Testes adicionais: sensibilidade à inicialização do produto (1) e
# ao operador de multiplicação (* versus +).
# ---------------------------------------------------------------------------

# Produto com um único ímpar: com inicialização 2, resultado seria 2*d; com 1, d.
@pytest.mark.parametrize("n, esperado", [(1, 1), (3, 3), (5, 5), (7, 7), (9, 9)])
def test_r1_inicializacao_produto_um_impar_sem_fator_extra(n, esperado):
    assert digits(n) == esperado


# Com operador "+" (soma) os resultados seriam diferentes do produto.
def test_r1_operador_multiplicacao_nao_soma_dois_impares():
    # produto 3*5 = 15; soma 3+5 = 8
    assert digits(35) == 15
    assert digits(53) == 15


def test_r1_operador_multiplicacao_nao_soma_tres_impares():
    # produto 1*3*5 = 15; soma 1+3+5 = 9
    assert digits(135) == 15


def test_r1_operador_multiplicacao_produto_de_pares_de_impares():
    # produto 7*9 = 63; soma 7+9 = 16
    assert digits(79) == 63


def test_r1_operador_multiplicacao_repeticao_do_mesmo_impar():
    # produto 3*3*3 = 27; soma 9
    assert digits(333) == 27


def test_r1_operador_multiplicacao_com_um_e_outro_impar():
    # produto 1*9 = 9; soma 10
    assert digits(19) == 9
    assert digits(91) == 9


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import digits


# ---------------------------------------------------------------------------
# R1 — Testes adicionais: sensibilidade à inicialização do produto (1)
# e ao operador de multiplicação (* versus - e +).
# ---------------------------------------------------------------------------

# Inicialização do produto: o fator inicial deve ser neutro (1).
@pytest.mark.parametrize("n, esperado", [(13, 3), (35, 15), (135, 15), (7913, 189)])
def test_r1_produto_inicial_neutro_com_varios_impares(n, esperado):
    assert digits(n) == esperado


def test_r1_produto_inicial_neutro_ao_final_com_pares():
    # ímpares 3 e 5 -> 15; com inicial 2 daria 30
    assert digits(2350) == 15
    assert digits(5032) == 15


# Operador de multiplicação: subtração não pode substituir o produto.
def test_r1_operador_nao_eh_subtracao_dois_impares():
    # produto 3*5 = 15; subtração 1-3-5 = -7
    assert digits(35) == 15


def test_r1_operador_nao_eh_subtracao_tres_impares():
    # produto 1*3*5 = 15; subtração 1-1-3-5 = -8
    assert digits(135) == 15


def test_r1_operador_nao_eh_soma_dois_impares():
    # produto 7*9 = 63; soma 7+9 = 16
    assert digits(79) == 63


def test_r1_operador_nao_eh_soma_repeticao_do_mesmo_impar():
    # produto 3*3*3 = 27; soma 9
    assert digits(333) == 27


def test_r1_operador_nao_eh_subtracao_ordem_invariante():
    # produto é comutativo; subtração não
    assert digits(53) == digits(35) == 15
