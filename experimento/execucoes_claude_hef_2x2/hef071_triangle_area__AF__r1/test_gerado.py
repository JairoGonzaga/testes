import pytest
from alvo import triangle_area


# R1 — Área de triângulo válido arredondada a 2 casas decimais


def test_r1_triangulo_retangulo_3_4_5():
    # Exemplo da especificação
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero():
    # Lado 2: área = sqrt(3) ~ 1.732 -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_arredondamento_duas_casas():
    # Triângulo 2, 3, 4: área = sqrt(7.5 * 5.5 * 4.5 * 3.5) ~ 2.9047 -> 2.90
    assert triangle_area(2, 3, 4) == 2.90


def test_r1_resultado_com_duas_casas_decimais():
    resultado = triangle_area(3, 4, 5)
    assert round(resultado, 2) == resultado


def test_r1_ordem_dos_lados_nao_altera_resultado():
    assert triangle_area(3, 4, 5) == triangle_area(5, 3, 4) == triangle_area(4, 5, 3)


# R1 — Triângulos inválidos retornam -1


def test_r1_lados_nao_formam_triangulo_exemplo():
    # Exemplo da especificação
    assert triangle_area(1, 2, 10) == -1


def test_r1_soma_de_dois_lados_menor_que_terceiro():
    assert triangle_area(1, 1, 3) == -1


def test_r1_ordem_invertida_tambem_invalida():
    assert triangle_area(10, 2, 1) == -1


# R1 — Valores-limite (fronteira da desigualdade estrita)


def test_r1_fronteira_soma_igual_ao_terceiro_lado_e_invalido():
    # 1 + 2 == 3: a regra exige soma ESTRITAMENTE maior
    assert triangle_area(1, 2, 3) == -1


def test_r1_logo_acima_da_fronteira_e_valido():
    # 1 + 2 > 2.999...: triângulo válido (área pequena, mas positiva)
    resultado = triangle_area(2, 2, 3.999)
    assert resultado != -1
    assert resultado > 0


def test_r1_fronteira_soma_de_outro_par_igual_e_invalido():
    # 2 + 3 == 5: par (b, c) com soma igual ao lado a
    assert triangle_area(5, 2, 3) == -1


# R1 — Entradas degeneradas / não positivas

def test_r1_lados_zero_nao_formam_triangulo():
    assert triangle_area(0, 0, 0) == -1


def test_r1_um_lado_zero_nao_forma_triangulo():
    assert triangle_area(0, 3, 4) == -1


def test_r1_lado_negativo_nao_forma_triangulo():
    assert triangle_area(-3, 4, 5) == -1
