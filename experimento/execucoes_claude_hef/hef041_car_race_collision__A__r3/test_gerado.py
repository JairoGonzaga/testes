import pytest

from alvo import car_race_collision


# R1 — Cada um dos n carros que vai da esquerda para a direita colide com
# cada um dos n carros que vai da direita para a esquerda exatamente uma vez.
# Logo, o número de colisões é n * n = n².


def test_r1_n_zero_sem_colisoes():
    # Fronteira inferior: sem carros, não há colisões.
    assert car_race_collision(0) == 0


def test_r1_n_um_uma_colisao():
    # Um carro em cada sentido colide exatamente uma vez.
    assert car_race_collision(1) == 1


def test_r1_n_dois_quatro_colisoes():
    assert car_race_collision(2) == 4


def test_r1_n_tres_nove_colisoes():
    assert car_race_collision(3) == 9


def test_r1_n_cinco_vinte_e_cinco_colisoes():
    assert car_race_collision(5) == 25


def test_r1_n_dez_cem_colisoes():
    assert car_race_collision(10) == 100


def test_r1_n_grande_segue_quadrado():
    # Verifica a regra para um valor maior, sem depender de constantes fixas.
    n = 1000
    assert car_race_collision(n) == n * n


def test_r1_crescimento_quadratico_consistente():
    # Cada carro de um sentido colide com todos do outro sentido: a diferença
    # entre n+1 e n deve ser (n+1)² - n² = 2n + 1.
    for n in range(0, 20):
        assert car_race_collision(n + 1) - car_race_collision(n) == 2 * n + 1


def test_r1_retorna_inteiro():
    resultado = car_race_collision(4)
    assert isinstance(resultado, int)
