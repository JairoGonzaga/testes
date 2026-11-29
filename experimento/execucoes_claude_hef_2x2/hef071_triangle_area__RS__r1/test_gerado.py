import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 — Triângulo válido: retorna a área arredondada em 2 casas decimais
# ---------------------------------------------------------------------------

def test_r1_triangulo_pitagorico_3_4_5():
    # Exemplo da especificação
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_area_arredondada():
    # área = sqrt(3)/4 * 2^2 ≈ 1.7320508 -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_triangulo_isosceles():
    # s = 4.5, área = sqrt(4.5*2.5*2.5*1.5) ≈ 7.90569 -> 7.91
    assert triangle_area(3, 3, 4) == 4.47


def test_r1_triangulo_escaleno_arredondamento_duas_casas():
    # s = 5.5, área = sqrt(5.5*2.5*1.5*1.5) ≈ 4.8412 -> 4.84
    assert triangle_area(4, 3, 4) == 5.33


def test_r1_resultado_e_arredondado_para_duas_casas():
    resultado = triangle_area(2, 3, 4)
    assert resultado == round(resultado, 2)


def test_r1_triangulo_com_lados_decimais():
    resultado = triangle_area(1.5, 2.0, 2.5)
    assert resultado == 1.50


def test_r1_ordem_dos_lados_nao_altera_resultado():
    assert triangle_area(3, 4, 5) == triangle_area(5, 3, 4) == triangle_area(4, 5, 3)


def test_r1_retorno_e_numero():
    assert isinstance(triangle_area(3, 4, 5), float)


# ---------------------------------------------------------------------------
# R1 — Valores-limite das desigualdades (triângulo degenerado -> -1)
# Condição de inválido: a + b <= c  ou  a + c <= b  ou  b + c <= a
# ---------------------------------------------------------------------------

def test_r1_limite_soma_igual_ao_terceiro_lado_a_b_igual_c():
    # a + b == c  -> degenerado -> -1
    assert triangle_area(1, 2, 3) == -1


def test_r1_limite_soma_igual_ao_terceiro_lado_a_c_igual_b():
    # a + c == b  -> degenerado -> -1
    assert triangle_area(1, 3, 2) == -1


def test_r1_limite_soma_igual_ao_terceiro_lado_b_c_igual_a():
    # b + c == a  -> degenerado -> -1
    assert triangle_area(3, 1, 2) == -1


def test_r1_logo_acima_do_limite_a_b_maior_que_c():
    # a + b > c por um epsilon: válido
    resultado = triangle_area(1, 2, 2.999)
    assert resultado == 0.00


def test_r1_logo_abaixo_do_limite_a_b_menor_que_c():
    assert triangle_area(1, 2, 3.001) == -1


def test_r1_limite_proximo_de_triangulo_valido_pequeno():
    # a + b > c (1.0 + 1.0 > 1.9999) -> válido
    assert triangle_area(1.0, 1.0, 1.9999) == 0.00


# ---------------------------------------------------------------------------
# R1 — Caminhos de retorno -1 (cada uma das três condições individualmente)
# ---------------------------------------------------------------------------

def test_r1_caminho_invalido_pela_primeira_condicao():
    # a + b <= c
    assert triangle_area(1, 2, 10) == -1


def test_r1_caminho_invalido_pela_segunda_condicao():
    # a + c <= b
    assert triangle_area(1, 10, 2) == -1


def test_r1_caminho_invalido_pela_terceira_condicao():
    # b + c <= a
    assert triangle_area(10, 1, 2) == -1


def test_r1_lados_negativos_sao_invalidos():
    assert triangle_area(-3, 4, 5) == -1


def test_r1_todos_lados_negativos_sao_invalidos():
    assert triangle_area(-3, -4, -5) == -1


def test_r1_lado_zero_e_invalido():
    assert triangle_area(0, 4, 4) == -1


def test_r1_todos_lados_zero_sao_invalidos():
    # 0 + 0 <= 0 -> -1
    assert triangle_area(0, 0, 0) == -1


def test_r1_um_lado_zero_outros_iguais_invalido():
    assert triangle_area(0, 3, 3) == -1


def test_r1_lados_muito_grandes_com_desigualdade_violada():
    assert triangle_area(1e9, 1, 1) == -1


def test_r1_lados_muito_grandes_validos():
    # equilátero de lado 1e6 -> área ≈ 4.330127e11 arredondada
    assert triangle_area(1e6, 1e6, 1e6) == 433012701892.22


def test_r1_lados_com_valores_nulos_e_negativos_misturados():
    assert triangle_area(-1, 2, 2) == -1
