```python
import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 - Triângulo válido: retorna a área arredondada com 2 casas decimais
# ---------------------------------------------------------------------------

def test_r1_triangulo_3_4_5_area_6_00():
    # Exemplo da docstring
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_area():
    # s = 3, área = sqrt(3*2*2*2) = sqrt(24) = 4.898... -> 4.9
    assert triangle_area(3, 3, 3) == 4.9


def test_r1_triangulo_isosceles_area():
    # s = 4, área = sqrt(4*2*2*1) = sqrt(16) = 4.0
    assert triangle_area(3, 3, 2) == 4.0


def test_r1_triangulo_escaleno_area_arredondada_duas_casas():
    # s = 4.5, área = sqrt(4.5*1.5*0.5*2.5) = sqrt(8.4375) = 2.9047... -> 2.9
    assert triangle_area(2, 3, 4) == 2.9


def test_r1_resultado_arredondado_para_duas_casas_decimais():
    # Garante que o arredondamento é feito com 2 casas
    resultado = triangle_area(2, 3, 4)
    assert resultado == round(resultado, 2)


def test_r1_triangulo_retangulo_area():
    # 5-12-13: s = 15, área = sqrt(15*10*3*2) = sqrt(900) = 30.0
    assert triangle_area(5, 12, 13) == 30.0


def test_r1_ordem_dos_lados_nao_altera_area():
    assert triangle_area(3, 4, 5) == triangle_area(5, 4, 3)
    assert triangle_area(3, 4, 5) == triangle_area(4, 5, 3)


def test_r1_lados_decimais_triangulo_valido():
    # s = 1.5, área = sqrt(1.5*0.5*0.5*0.5) = sqrt(0.1875) = 0.4330... -> 0.43
    assert triangle_area(0.5, 1.0, 1.0) == 0.43


def test_r1_tipo_de_retorno_float_para_triangulo_valido():
    assert isinstance(triangle_area(3, 4, 5), float)


# ---------------------------------------------------------------------------
# R1 - Triângulo inválido: retorna -1
# ---------------------------------------------------------------------------

def test_r1_triangulo_invalido_exemplo_docstring():
    # Exemplo da docstring
    assert triangle_area(1, 2, 10) == -1


def test_r1_triangulo_invalido_soma_igual_ao_terceiro_lado_a_b_igual_c():
    # a + b == c  -> limite da condição (<=)
    assert triangle_area(1, 2, 3) == -1


def test_r1_triangulo_invalido_soma_igual_ao_terceiro_lado_a_c_igual_b():
    # a + c == b  -> limite da segunda condição
    assert triangle_area(1, 3, 2) == -1


def test_r1_triangulo_invalido_soma_igual_ao_terceiro_lado_b_c_igual_a():
    # b + c == a  -> limite da terceira condição
    assert triangle_area(3, 1, 2) == -1


def test_r1_triangulo_invalido_a_b_menor_que_c():
    assert triangle_area(1, 1, 3) == -1


def test_r1_triangulo_invalido_a_c_menor_que_b():
    assert triangle_area(1, 3, 1) == -1


def test_r1_triangulo_invalido_b_c_menor_que_a():
    assert triangle_area(3, 1, 1) == -1


def test_r1_limite_logo_acima_da_desigualdade_triangular_retorna_area():
    # a + b = 3.0001 > c = 3 -> triângulo válido
    resultado = triangle_area(1, 2.0001, 3)
    assert resultado != -1
    assert isinstance(resultado, float)


def test_r1_limite_exatamente_na_desigualdade_triangular_retorna_menos_um():
    # a + b == c exatamente -> inválido
    assert triangle_area(1, 2, 3) == -1


# ---------------------------------------------------------------------------
# R1 - Lados não positivos (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_lado_zero_com_outros_lados_positivos_retorna_menos_um():
    # 0 + 1 <= 1 -> inválido
    assert triangle_area(0, 1, 1) == -1


def test_r1_todos_lados_zero_retorna_menos_um():
    assert triangle_area(0, 0, 0) == -1


def test_r1_lado_negativo_retorna_menos_um():
    # -1 + 2 <= 2 -> inválido
    assert triangle_area(-1, 2, 2) == -1


def test_r1_todos_lados_negativos_retorna_menos_um():
    assert triangle_area(-3, -4, -5) == -1


# ---------------------------------------------------------------------------
# R1 - Ramos de desigualdade (cobertura de cada if)
# ---------------------------------------------------------------------------

def test_r1_ramo_primeira_condicao_verdadeira():
    # a + b <= c verdadeiro, demais falsos
    assert triangle_area(1, 1, 5) == -1


def test_r1_ramo_segunda_condicao_verdadeira():
    # a + c <= b verdadeiro
    assert triangle_area(1, 5, 1) == -1


def test_r1_ramo_terceira_condicao_verdadeira():
    # b + c <= a verdadeiro
    assert triangle_area(5, 1, 1) == -1


def test_r1_ramo_nenhuma_condicao_verdadeira_calcula_area():
    assert triangle_area(3, 4, 5) == 6.00


# ---------------------------------------------------------------------------
# Tipos de entrada
# ---------------------------------------------------------------------------

def test_r1_entradas_inteiras_e_float_equivalentes():
    assert triangle_area(3, 4, 5) == triangle_area(3.0, 4.0, 5.0)
</reasoning_effort>
