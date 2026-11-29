import pytest

from alvo import car_race_collision


# R1 — Cada um dos n carros que vai da esquerda para a direita colide com cada um
# dos n carros que vai da direita para a esquerda; o número de colisões é n**2.


def test_r1_n_zero_retorna_zero():
    # Valor-limite inferior: sem carros não há colisões.
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_um():
    # Menor caso com colisão: um carro de cada lado.
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro():
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove():
    assert car_race_collision(3) == 9


def test_r1_n_dez_retorna_cem():
    assert car_race_collision(10) == 100


def test_r1_n_grande_retorna_quadrado_exato():
    # Valor grande para fixar o comportamento de crescimento quadrático.
    assert car_race_collision(1000) == 1_000_000


def test_r1_crescimento_quadratico_entre_valores_consecutivos():
    # Diferença entre n+1 e n deve ser 2n+1 (propriedade de n**2).
    for n in range(0, 20):
        assert car_race_collision(n + 1) - car_race_collision(n) == 2 * n + 1


def test_r1_retorna_inteiro():
    resultado = car_race_collision(7)
    assert isinstance(resultado, int)
    assert resultado == 49


def test_r1_valores_vizinhos_do_limite_inferior():
    # Verifica os primeiros valores para fixar o comportamento logo acima do zero.
    assert car_race_collision(1) == 1
    assert car_race_collision(2) == 4


def test_r1_n_negativo_retorna_quadrado_positivo():
    # Entrada inválida pela semântica (número de carros), mas o código atual
    # não a rejeita e devolve n**2. Fixamos esse comportamento atual.
    assert car_race_collision(-1) == 1
    assert car_race_collision(-3) == 9


def test_r1_n_negativo_grande_retorna_quadrado():
    assert car_race_collision(-10) == 100


def test_r1_simetria_em_relacao_ao_sinal():
    # Como o código usa n**2, car_race_collision(n) == car_race_collision(-n).
    for n in range(0, 10):
        assert car_race_collision(n) == car_race_collision(-n)
