import pytest

from alvo import even_odd_count


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_negativo_docstring():
    # Exemplo da docstring: -12 -> digitos "1","2" -> 1 par, 1 impar
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    # Exemplo da docstring: 123 -> digitos "1","2","3" -> 1 par, 2 impares
    assert even_odd_count(123) == (1, 2)


# ---------------------------------------------------------------------------
# R1 - Caminho do if (digito par: int(i) % 2 == 0 -> even_count += 1)
# ---------------------------------------------------------------------------

def test_r1_if_digito_par_unico():
    # Um unico digito par exercita apenas o ramo if
    assert even_odd_count(2) == (1, 0)


def test_r1_if_todos_digitos_pares():
    assert even_odd_count(2468) == (4, 0)


def test_r1_if_digito_zero_e_par():
    # Zero e par: fronteira inferior dos digitos (0 % 2 == 0)
    assert even_odd_count(0) == (1, 0)


def test_r1_if_digito_oito_e_par():
    # Digito 8 no limite superior dos pares
    assert even_odd_count(8) == (1, 0)


# ---------------------------------------------------------------------------
# R1 - Caminho do else (digito impar -> odd_count += 1)
# ---------------------------------------------------------------------------

def test_r1_else_digito_impar_unico():
    assert even_odd_count(1) == (0, 1)


def test_r1_else_todos_digitos_impares():
    assert even_odd_count(13579) == (0, 5)


def test_r1_else_digito_nove_e_impar():
    # Digito 9 no limite superior dos impares
    assert even_odd_count(9) == (0, 1)


# ---------------------------------------------------------------------------
# R1 - Laco for sobre os digitos (iteracoes zero, uma e varias)
# ---------------------------------------------------------------------------

def test_r1_laco_zero_iteracoes_numero_zero_gera_um_digito():
    # Zero ainda gera um digito "0" -> nao ha caso de zero iteracoes
    assert even_odd_count(0) == (1, 0)


def test_r1_laco_mistura_pares_e_impares():
    # Mistura alternada para exercitar ambos os ramos em sequencia
    assert even_odd_count(102030) == (4, 2)


# ---------------------------------------------------------------------------
# R1 - Tratamento de sinal (abs) e valores de fronteira
# ---------------------------------------------------------------------------

def test_r1_abs_negativo_e_positivo_equivalentes():
    # abs(num) faz o sinal ser irrelevante
    assert even_odd_count(-123) == even_odd_count(123) == (1, 2)


def test_r1_abs_negativo_um_digito():
    assert even_odd_count(-7) == (0, 1)


def test_r1_abs_negativo_zero():
    # -0 == 0 em inteiros
    assert even_odd_count(-0) == (1, 0)


def test_r1_numero_com_um_digito_limite_inferior():
    # Fronteira inferior de numero de um digito
    assert even_odd_count(5) == (0, 1)


def test_r1_numero_com_um_digito_limite_superior_de_dez():
    # 10 e o menor numero de dois digitos
    assert even_odd_count(10) == (1, 1)


def test_r1_numero_grande():
    assert even_odd_count(9876543210) == (5, 5)


def test_r1_numero_grande_negativo():
    assert even_odd_count(-9876543210) == (5, 5)


def test_r1_repeticao_de_digito_par():
    assert even_odd_count(222) == (3, 0)


def test_r1_repeticao_de_digito_impar():
    assert even_odd_count(333) == (0, 3)


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas (comportamento atual: abs() em nao-numero levanta
# TypeError; float tem str com ponto, int('.') levanta ValueError)
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_string_levanta_typeerror():
    # abs("12") levanta TypeError antes de qualquer processamento
    with pytest.raises(TypeError):
        even_odd_count("12")


def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_count(None)


def test_r1_entrada_invalida_float_levanta_valueerror():
    # abs(12.5) = 12.5 -> str "12.5" -> int(".") levanta ValueError
    with pytest.raises(ValueError):
        even_odd_count(12.5)
