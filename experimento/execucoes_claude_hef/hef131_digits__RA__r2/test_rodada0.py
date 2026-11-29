import pytest
from alvo import digits


# ---------------------------------------------------------------------------
# R1 - Produto dos dígitos ímpares; retorna 0 se todos forem pares.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_um_digito_impar():
    assert digits(1) == 1


def test_r1_exemplo_docstring_todos_pares_retorna_zero():
    assert digits(4) == 0


def test_r1_exemplo_docstring_235_produto_dos_impares():
    assert digits(235) == 15


# Caminho: odd_count == 0 (if verdadeiro -> return 0)
def test_r1_todos_pares_multiplos_digitos_retorna_zero():
    assert digits(2468) == 0


def test_r1_zero_unico_digito_par_retorna_zero():
    assert digits(0) == 0


def test_r1_todos_pares_com_zeros_intermediarios_retorna_zero():
    assert digits(20402) == 0


# Caminho: odd_count > 0 (else -> return product)
def test_r1_todos_impares_retorna_produto():
    assert digits(13579) == 1 * 3 * 5 * 7 * 9  # 945


def test_r1_um_unico_impar_entre_pares_retorna_o_impar():
    assert digits(2461) == 1


def test_r1_impar_nove_unico_digito():
    assert digits(9) == 9


def test_r1_impar_tres_unico_digito():
    assert digits(3) == 3


def test_r1_impar_um_com_pares_a_esquerda_e_direita():
    assert digits(4172) == 7


# Limite do módulo: 1 é ímpar (resto 1), 0 é par (resto 0)
def test_r1_limite_resto_1_eh_contado_como_impar():
    assert digits(1) == 1


def test_r1_limite_resto_0_nao_eh_contado_como_impar():
    assert digits(0) == 0


def test_r1_limite_2_eh_par_retorna_zero():
    assert digits(2) == 0


def test_r1_limite_8_eh_par_retorna_zero():
    assert digits(8) == 0


# Produto com dígito 1 não altera o resultado (elemento neutro)
def test_r1_digito_um_nao_altera_produto():
    assert digits(51) == 5


def test_r1_produto_com_repeticoes_de_impares():
    assert digits(3333) == 81


def test_r1_produto_com_zeros_e_impares_ignora_zeros():
    assert digits(1031) == 3


# Produto que resulta em valor grande (sem overflow em Python)
def test_r1_produto_grande_de_impares():
    assert digits(99999) == 9 ** 5  # 59049


# Entradas numéricas com muitos dígitos
def test_r1_numero_grande_misto():
    assert digits(123456789) == 1 * 3 * 5 * 7 * 9  # 945


def test_r1_numero_grande_somente_pares_retorna_zero():
    assert digits(24680246802468) == 0


# Entradas inválidas: o código converte via str(n); valores negativos
# incluem o sinal '-', que int('-') levanta ValueError.
def test_r1_entrada_negativa_levanta_value_error():
    with pytest.raises(ValueError):
        digits(-235)


# Entrada não numérica convertida para string gera erro na conversão int
def test_r1_entrada_float_levanta_value_error():
    with pytest.raises(ValueError):
        digits(2.5)


def test_r1_entrada_string_numerica_funciona_pelo_str():
    # str("235") == "235", então o comportamento atual aceita strings de dígitos
    assert digits("235") == 15


def test_r1_entrada_string_nao_numerica_levanta_value_error():
    with pytest.raises(ValueError):
        digits("abc")


def test_r1_entrada_none_levanta_value_error():
    # str(None) == "None"; int("N") levanta ValueError
    with pytest.raises(ValueError):
        digits(None)
