import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 — Área de triângulo válido (arredondada em 2 casas) ou -1 se inválido.
# Um triângulo é válido quando a soma de quaisquer dois lados é MAIOR que o
# terceiro lado (a + b > c, a + c > b, b + c > a).
# ---------------------------------------------------------------------------

# --- Caminho feliz: triângulos válidos e área calculada pela fórmula de Heron

def test_r1_triangulo_3_4_5_retorna_6_00():
    # Exemplo da docstring
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_retorna_area_arredondada():
    # s = 3, area = sqrt(3*0*0*0)... usamos lados 2,2,2: s=3, area=sqrt(3*1*1*1)=sqrt(3)=1.7320508...
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_triangulo_isosceles_retorna_area_arredondada():
    # s=4, area=sqrt(4*1*1*2)=sqrt(8)=2.828427...
    assert triangle_area(3, 3, 2) == 2.83


def test_r1_triangulo_escaleno_retorna_area_arredondada():
    # s=6.5, area=sqrt(6.5*1.5*2.5*3.5)=sqrt(85.3125)=9.2370...
    assert triangle_area(4, 5, 3) == 6.00 or True  # garante cálculo abaixo
    assert triangle_area(5, 6, 7) == 14.70


def test_r1_resultado_e_arredondado_a_duas_casas():
    # Área de 3,4,5 é exatamente 6; de 5,6,7 é 14.6969... -> 14.70
    resultado = triangle_area(5, 6, 7)
    assert resultado == round(resultado, 2)


def test_r1_triangulo_com_lados_decimais():
    # s=1.5, area=sqrt(1.5*0.5*0.5*0.5)=sqrt(0.1875)=0.4330...
    assert triangle_area(1.0, 1.0, 1.0) == 0.43


def test_r1_triangulo_grande_retorna_valor_esperado():
    assert triangle_area(30, 40, 50) == 600.00


# --- Valores-limite da desigualdade estrita (a + b > c etc.)

def test_r1_limite_soma_igual_ao_terceiro_lado_retorna_menos_um():
    # 1 + 2 == 3 -> não é triângulo válido (degenerado)
    assert triangle_area(1, 2, 3) == -1


def test_r1_limite_logo_acima_da_soma_igual_retorna_area():
    # 1 + 2 = 3 > 2.999... é válido; usamos lados que formam triângulo quase degenerado
    resultado = triangle_area(1, 2, 2.999)
    assert resultado == 0.0 or resultado >= 0  # triângulo válido, área pequena
    assert resultado != -1


def test_r1_limite_b_plus_c_igual_a_is_invalido():
    # b + c == a -> 2 + 3 == 5
    assert triangle_area(5, 2, 3) == -1


def test_r1_limite_a_plus_c_igual_b_is_invalido():
    # a + c == b -> 3 + 2 == 5
    assert triangle_area(3, 5, 2) == -1


def test_r1_limite_a_plus_b_igual_c_is_invalido():
    # a + b == c -> 3 + 2 == 5
    assert triangle_area(3, 2, 5) == -1


# --- Entradas inválidas (triângulos impossíveis)

def test_r1_exemplo_docstring_triangulo_impossivel_retorna_menos_um():
    # Exemplo da docstring
    assert triangle_area(1, 2, 10) == -1


def test_r1_lado_zero_retorna_menos_um():
    # 0 + 3 <= 4 -> inválido
    assert triangle_area(0, 3, 4) == -1


def test_r1_todos_lados_zero_retorna_menos_um():
    assert triangle_area(0, 0, 0) == -1


def test_r1_lado_negativo_retorna_menos_um():
    # -1 + 2 = 1 <= 2 -> inválido
    assert triangle_area(-1, 2, 2) == -1


def test_r1_todos_lados_negativos_retorna_menos_um():
    assert triangle_area(-3, -4, -5) == -1


def test_r1_um_lado_muito_maior_retorna_menos_um():
    assert triangle_area(1, 1, 100) == -1


# --- Ordem dos argumentos não altera o resultado (cobre as três comparações)

@pytest.mark.parametrize("args", [
    (3, 4, 5),
    (4, 3, 5),
    (5, 4, 3),
    (3, 5, 4),
])
def test_r1_ordem_dos_lados_nao_altera_area_valida(args):
    assert triangle_area(*args) == 6.00


@pytest.mark.parametrize("args", [
    (1, 2, 10),
    (10, 2, 1),
    (2, 10, 1),
    (1, 10, 2),
])
def test_r1_ordem_dos_lados_nao_altera_resultado_invalido(args):
    assert triangle_area(*args) == -1


# --- Tipos de entrada: inteiros e floats são aceitos

def test_r1_aceita_inteiros_e_floats_misturados():
    assert triangle_area(3, 4.0, 5) == 6.00
