import pytest

from alvo import car_race_collision


# R1 — O número de colisões é n**2 (cada um dos n carros da esquerda para a direita
# colide com cada um dos n carros da direita para a esquerda).


def test_r1_zero_carros_gera_zero_colisoes():
    assert car_race_collision(0) == 0


def test_r1_um_carro_de_cada_lado_gera_uma_colisao():
    assert car_race_collision(1) == 1


def test_r1_dois_carros_de_cada_lado_gera_quatro_colisoes():
    assert car_race_collision(2) == 4


def test_r1_tres_carros_de_cada_lado_gera_nove_colisoes():
    assert car_race_collision(3) == 9


def test_r1_cinco_carros_de_cada_lado_gera_vinte_e_cinco_colisoes():
    assert car_race_collision(5) == 25


def test_r1_dez_carros_de_cada_lado_gera_cem_colisoes():
    assert car_race_collision(10) == 100


def test_r1_valor_grande_segue_quadrado_perfeito():
    assert car_race_collision(1000) == 1_000_000


def test_r1_resultado_e_inteiro():
    resultado = car_race_collision(4)
    assert isinstance(resultado, int)
    assert resultado == 16


def test_r1_crescimento_quadratico_entre_valores_consecutivos():
    # Diferença entre n+1 e n deve ser 2n+1
    for n in range(0, 10):
        assert car_race_collision(n + 1) - car_race_collision(n) == 2 * n + 1


def test_r1_valor_limite_inferior_zero_nao_e_negativo():
    assert car_race_collision(0) >= 0


def test_r1_valor_limite_um_e_identidade_do_quadrado():
    assert car_race_collision(1) == 1 ** 2


def test_r1_entrada_negativa_retorna_quadrado_do_valor():
    # O código atual não valida entrada: aplica n**2 diretamente.
    assert car_race_collision(-1) == 1
    assert car_race_collision(-3) == 9


def test_r1_entrada_float_retorna_quadrado_float():
    # O código atual não valida tipo: aplica n**2 diretamente.
    assert car_race_collision(2.0) == 4.0
    assert car_race_collision(1.5) == 2.25
