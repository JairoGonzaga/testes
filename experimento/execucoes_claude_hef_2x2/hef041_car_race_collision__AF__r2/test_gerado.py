import pytest

from alvo import car_race_collision


# R1 — Cada um dos n carros que vai da esquerda para a direita colide com cada
# um dos n carros que vai da direita para a esquerda, totalizando n * n colisões.
# Os carros são infinitamente resistentes, então continuam seu trajeto após a colisão.


def test_r1_n_zero_retorna_zero_colisoes():
    # Sem carros, não há nenhuma colisão possível.
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_uma_colisao():
    # Um carro de cada lado se cruza exatamente uma vez.
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro_colisoes():
    # 2 carros para cada lado geram 2 * 2 = 4 colisões.
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove_colisoes():
    # 3 carros para cada lado geram 3 * 3 = 9 colisões.
    assert car_race_collision(3) == 9


def test_r1_n_cinco_retorna_vinte_e_cinco_colisoes():
    # 5 carros para cada lado geram 5 * 5 = 25 colisões.
    assert car_race_collision(5) == 25


def test_r1_n_dez_retorna_cem_colisoes():
    # 10 carros para cada lado geram 10 * 10 = 100 colisões.
    assert car_race_collision(10) == 100


def test_r1_resultado_cresce_com_n():
    # Aumentar n em um aumenta o número de colisões (quadrado perfeito crescente).
    resultados = [car_race_collision(k) for k in range(6)]
    assert resultados == sorted(resultados)
    assert len(set(resultados)) == len(resultados)


def test_r1_resultado_e_quadrado_perfeito_de_n():
    # Verifica a relação n * n para uma faixa de valores.
    for n in range(0, 15):
        assert car_race_collision(n) == n * n
