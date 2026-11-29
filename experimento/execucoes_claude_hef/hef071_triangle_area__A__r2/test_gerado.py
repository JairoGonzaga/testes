import pytest
from alvo import triangle_area


# R1 — Área de triângulo válido arredondada para 2 casas decimais
# R1 — Triângulo inválido (soma de dois lados não é maior que o terceiro) retorna -1

def test_r1_triangulo_valido_exemplo_3_4_5():
    # Exemplo da docstring: triangle_area(3, 4, 5) == 6.00
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_invalido_exemplo_1_2_10():
    # Exemplo da docstring: triangle_area(1, 2, 10) == -1
    assert triangle_area(1, 2, 10) == -1


def test_r1_arredondamento_duas_casas_decimais():
    # Triângulo 2, 2, 2: área = sqrt(3) ≈ 1.7320508... -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_resultado_arredondado_para_duas_casas():
    # Triângulo 3, 3, 3: área = (9/4)*sqrt(3) ≈ 3.8971... -> 3.90
    assert triangle_area(3, 3, 3) == 3.90


def test_r1_triangulo_valido_com_lados_nao_inteiros():
    # Triângulo 1.5, 2, 2.5 é retângulo: área = 1.5 * 2 / 2 = 1.5
    assert triangle_area(1.5, 2, 2.5) == 1.50


# Valores-limite (fronteira da desigualdade estrita) — R1

def test_r1_limite_soma_igual_ao_terceiro_lado_nao_e_valido():
    # 1 + 2 == 3: soma não é estritamente maior, portanto inválido
    assert triangle_area(1, 2, 3) == -1


def test_r1_limite_soma_levemente_maior_que_terceiro_lado_e_valido():
    # 1 + 2 > 2.999: válido; triângulo quase degenerado tem área pequena
    resultado = triangle_area(1, 2, 2.999)
    assert resultado != -1
    assert resultado == pytest.approx(0.0, abs=0.01)


def test_r1_limite_lado_zero_nao_e_valido():
    # Lado nulo: 0 + 3 == 3 não é estritamente maior que 3 -> inválido
    assert triangle_area(0, 3, 3) == -1


# Entradas inválidas (não formam triângulo) — R1

def test_r1_triangulo_invalido_um_lado_muito_grande():
    # 2 + 3 < 10 -> inválido
    assert triangle_area(2, 3, 10) == -1


def test_r1_triangulo_invalido_ordem_dos_lados_nao_altera_resultado():
    # Mesmo triângulo inválido em outra ordem continua inválido
    assert triangle_area(10, 2, 3) == -1
    assert triangle_area(3, 10, 2) == -1


def test_r1_triangulo_valido_ordem_dos_lados_nao_altera_resultado():
    # Mesmo triângulo válido em outra ordem produz a mesma área
    assert triangle_area(5, 3, 4) == 6.00
    assert triangle_area(4, 5, 3) == 6.00
