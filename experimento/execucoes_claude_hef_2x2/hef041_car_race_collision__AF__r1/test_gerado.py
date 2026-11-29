import pytest
from alvo import car_race_collision


# R1 — Cada um dos n carros que vai da esquerda para a direita colide com cada um dos n
# carros que vai da direita para a esquerda exatamente uma vez, logo o número de
# colisões é n * n.

def test_r1_n_zero_retorna_zero():
    # Fronteira inferior: sem carros não há colisões.
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_uma_colisao():
    # Um carro de cada lado colide exatamente uma vez.
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro_colisoes():
    # 2 carros x 2 carros = 4 colisões.
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove_colisoes():
    assert car_race_collision(3) == 9


def test_r1_n_grande_segue_produto_n_quadrado():
    # Verifica a regra para um valor maior que os casos pequenos.
    assert car_race_collision(10) == 100


@pytest.mark.parametrize("n", [1, 2, 5, 7, 20])
def test_r1_colisoes_sao_n_ao_quadrado(n):
    # Cada carro da primeira fila colide com cada carro da segunda fila: n^2 pares.
    assert car_race_collision(n) == n * n
