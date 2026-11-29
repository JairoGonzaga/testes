import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 - Área de triângulo válido (desigualdade triangular estrita), arredondada
#      para 2 casas decimais. Inválido -> -1.
# ---------------------------------------------------------------------------

# Caminho: triângulo válido (nenhuma condição do if é verdadeira)

def test_r1_triangulo_3_4_5_retorna_6_00():
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_valido_retorno_arredondado_2_casas():
    # 3-4-5 -> 6.0; 2-2-3 -> sqrt(s(s-a)(s-b)(s-c)) com s=3.5 -> 1.984313...
    assert triangle_area(2, 2, 3) == 1.98


def test_r1_triangulo_equilatero_arredondado():
    # lado 1: área = sqrt(3)/4 = 0.4330127... -> 0.43
    assert triangle_area(1, 1, 1) == 0.43


def test_r1_triangulo_equilatero_lado_2():
    # lado 2: área = sqrt(3) = 1.7320508... -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_retorno_e_float_em_triangulo_valido():
    resultado = triangle_area(3, 4, 5)
    assert isinstance(resultado, float)


def test_r1_resultado_tem_no_maximo_duas_casas_decimais():
    resultado = triangle_area(2, 2, 3)
    assert round(resultado, 2) == resultado


def test_r1_ordem_dos_lados_nao_altera_area():
    assert triangle_area(3, 4, 5) == triangle_area(5, 4, 3)
    assert triangle_area(3, 4, 5) == triangle_area(4, 5, 3)


# ---------------------------------------------------------------------------
# R1 - Caminho inválido: qualquer uma das três comparações verdadeira -> -1
# Condição 1: a + b <= c
# Condição 2: a + c <= b
# Condição 3: b + c <= a
# ---------------------------------------------------------------------------

# Condição 1: a + b <= c (exemplo da docstring)

def test_r1_invalido_exemplo_docstring_1_2_10_retorna_menos_1():
    assert triangle_area(1, 2, 10) == -1


def test_r1_invalido_condicao1_soma_menor_que_terceiro_lado():
    assert triangle_area(1, 2, 4) == -1


def test_r1_invalido_condicao1_fronteira_soma_igual_ao_terceiro_lado():
    # a + b == c -> <= é verdadeiro -> -1 (degenerado não é válido)
    assert triangle_area(1, 2, 3) == -1


def test_r1_limite_condicao1_logo_acima_da_fronteira_e_valido():
    # a + b = 3.0001 > c = 3 -> passa na condição 1; testa também c + ... válido
    # Usando 2, 2, 3.999 -> a+b=4 > 3.999 -> válido
    resultado = triangle_area(2, 2, 3.999)
    assert resultado != -1
    assert isinstance(resultado, float)


# Condição 2: a + c <= b

def test_r1_invalido_condicao2_soma_menor_que_segundo_lado():
    assert triangle_area(1, 10, 2) == -1


def test_r1_invalido_condicao2_fronteira_soma_igual_ao_segundo_lado():
    # a + c == b -> -1
    assert triangle_area(1, 3, 2) == -1


def test_r1_limite_condicao2_logo_acima_da_fronteira_e_valido():
    # a + c = 4 > b = 3.999 -> válido
    resultado = triangle_area(2, 3.999, 2)
    assert resultado != -1


# Condição 3: b + c <= a

def test_r1_invalido_condicao3_soma_menor_que_primeiro_lado():
    assert triangle_area(10, 1, 2) == -1


def test_r1_invalido_condicao3_fronteira_soma_igual_ao_primeiro_lado():
    # b + c == a -> -1
    assert triangle_area(3, 1, 2) == -1


def test_r1_limite_condicao3_logo_acima_da_fronteira_e_valido():
    # b + c = 4 > a = 3.999 -> válido
    resultado = triangle_area(3.999, 2, 2)
    assert resultado != -1


# Múltiplas condições verdadeiras simultaneamente

def test_r1_invalido_todos_os_lados_zero():
    # 0 + 0 <= 0 em todas as condições -> -1
    assert triangle_area(0, 0, 0) == -1


def test_r1_invalido_lados_negativos():
    assert triangle_area(-1, -1, -1) == -1


def test_r1_invalido_um_lado_negativo_e_demais_positivos():
    assert triangle_area(-1, 2, 2) == -1


# Valores-limite: lados zero

def test_r1_invalido_lado_zero_com_outros_positivos():
    # a=0, b=1, c=1: b + c = 2 > a=0; a+b = 1 <= c=1 -> -1
    assert triangle_area(0, 1, 1) == -1


def test_r1_invalido_dois_lados_zero():
    assert triangle_area(0, 0, 5) == -1


# ---------------------------------------------------------------------------
# R1 - Tipos não numéricos: comportamento atual do código (não tratado
#      explicitamente; a exceção propagada é registrada como comportamento).
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_numerica_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area("3", 4, 5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 4, 5)


# ---------------------------------------------------------------------------
# R1 - Aceita floats e inteiros, com arredondamento aplicado
# ---------------------------------------------------------------------------

def test_r1_aceita_floats_triangulo_valido():
    assert triangle_area(3.0, 4.0, 5.0) == 6.00


def test_r1_aceita_misto_int_float():
    assert triangle_area(3, 4.0, 5) == 6.00


