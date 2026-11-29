import pytest

from alvo import car_race_collision


# R1 — Número de colisões é n**2 (cada um dos n carros da esquerda
# colide com cada um dos n carros da direita).


def test_r1_n_zero_retorna_zero():
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_um():
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro():
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove():
    assert car_race_collision(3) == 9


def test_r1_n_pequeno_pares_quadrados_perfeitos():
    for n in range(0, 11):
        assert car_race_collision(n) == n * n


def test_r1_n_grande_100():
    assert car_race_collision(100) == 10000


def test_r1_n_grande_1000():
    assert car_race_collision(1000) == 1_000_000


def test_r1_crescimento_quadratico_nao_linear():
    # Garante que o resultado não é linear (ex.: 2*n) nem n**3.
    assert car_race_collision(4) == 16
    assert car_race_collision(4) != 2 * 4
    assert car_race_collision(4) != 4 ** 3


def test_r1_valores_limite_vizinhos_de_quadrados():
    # Valores imediatamente antes e depois de um quadrado perfeito.
    assert car_race_collision(9) == 81
    assert car_race_collision(10) == 100
    assert car_race_collision(11) == 121


def test_r1_retorno_e_inteiro():
    resultado = car_race_collision(5)
    assert isinstance(resultado, int)
    assert resultado == 25


def test_r1_simetria_entrada_repetida_mesmo_resultado():
    # Chamadas repetidas com a mesma entrada são determinísticas.
    assert car_race_collision(7) == car_race_collision(7) == 49


# Entradas negativas: o código atual não as valida; devolve n**2
# (ex.: -3 -> 9). O comportamento é fixado como está.


def test_r1_entrada_negativa_um_retorna_um():
    assert car_race_collision(-1) == 1


def test_r1_entrada_negativa_tres_retorna_nove():
    assert car_race_collision(-3) == 9


@pytest.mark.parametrize("n, esperado", [(-1, 1), (-2, 4), (-10, 100)])
def test_r1_entradas_negativas_parametrizadas(n, esperado):
    assert car_race_collision(n) == esperado
