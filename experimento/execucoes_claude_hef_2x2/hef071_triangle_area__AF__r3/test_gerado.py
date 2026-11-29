import pytest
from alvo import triangle_area


# R1 — Área de triângulo válido arredondada em 2 casas decimais
# R1 — Triângulo inválido retorna -1
# (Soma de quaisquer dois lados deve ser MAIOR que o terceiro lado)


def test_r1_exemplo_triangulo_valido_3_4_5():
    # Exemplo da docstring: triangle_area(3, 4, 5) == 6.00
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_exemplo_triangulo_invalido_1_2_10():
    # Exemplo da docstring: triangle_area(1, 2, 10) == -1
    assert triangle_area(1, 2, 10) == -1


def test_r1_triangulo_valido_equilatero_area_arredondada():
    # Lado 2: área = sqrt(3) ≈ 1.7320508 -> arredondada para 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_resultado_arredondado_duas_casas_decimais():
    # Triângulo (1, 1, 1): área = sqrt(3)/4 ≈ 0.4330127 -> 0.43
    assert triangle_area(1, 1, 1) == 0.43


def test_r1_ordem_dos_lados_nao_altera_resultado():
    # Triângulo válido independe da ordem dos lados
    assert triangle_area(5, 4, 3) == 6.00
    assert triangle_area(4, 5, 3) == 6.00


# Fronteiras da desigualdade triangular (soma == terceiro lado NÃO é válido)

def test_r1_fronteira_soma_igual_ao_terceiro_lado_e_invalido():
    # 1 + 2 == 3 -> não é estritamente maior -> inválido
    assert triangle_area(1, 2, 3) == -1


def test_r1_fronteira_logo_acima_da_soma_e_valido():
    # 1 + 2 > 2.999 -> válido (desigualdade estrita, logo abaixo da fronteira)
    resultado = triangle_area(1, 2, 2.999)
    assert resultado != -1
    assert isinstance(resultado, float)


def test_r1_lado_igual_a_soma_dos_outros_dois_e_invalido():
    # Caso degenerado: c == a + b
    assert triangle_area(3, 4, 7) == -1


def test_r1_um_dos_lados_muito_grande_e_invalido():
    assert triangle_area(1, 1, 100) == -1


def test_r1_triangulo_invalido_com_qualquer_par_nao_satisfazendo_desigualdade():
    # Falha no par (a, c): 1 + 3 == 4? Aqui a = 1, b = 4, c = 3 -> 1 + 3 == 4 (não >)
    assert triangle_area(1, 4, 3) == -1
    # Falha no par (b, c): 4 + 3 não é o problema; verifica-se a = 10 com b = 2, c = 3
    assert triangle_area(10, 2, 3) == -1
