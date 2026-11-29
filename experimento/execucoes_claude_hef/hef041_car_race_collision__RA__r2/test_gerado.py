import pytest

from alvo import car_race_collision


# R1 — O número de colisões é n**2 (cada um dos n carros da esquerda para a direita
# colide com cada um dos n carros da direita para a esquerda).


def test_r1_n_zero_retorna_zero():
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_um():
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro():
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove():
    assert car_race_collision(3) == 9


def test_r1_n_quatro_retorna_dezesseis():
    assert car_race_collision(4) == 16


def test_r1_n_dez_retorna_cem():
    assert car_race_collision(10) == 100


def test_r1_n_grande_retorna_quadrado_exato():
    assert car_race_collision(1000) == 1_000_000


def test_r1_resultado_e_inteiro():
    resultado = car_race_collision(5)
    assert isinstance(resultado, int)
    assert resultado == 25


def test_r1_crescimento_quadratico_entre_valores_consecutivos():
    # Diferença entre n+1 e n deve ser 2n+1 (propriedade do quadrado).
    for n in range(0, 20):
        assert car_race_collision(n + 1) - car_race_collision(n) == 2 * n + 1


def test_r1_simetria_com_valores_proximos_do_limite_zero():
    # Valores-limite próximos de zero: 0 e 1 são os únicos casos com n**2 == n.
    assert car_race_collision(0) == 0
    assert car_race_collision(1) == 1
    assert car_race_collision(2) != 2


def test_r1_n_negativo_retorna_quadrado_positivo():
    # O código não valida entradas: n**2 é positivo para n negativo.
    assert car_race_collision(-1) == 1
    assert car_race_collision(-3) == 9


def test_r1_entrada_nao_inteira_float_inteiro_equivalente():
    # O código não valida tipo: 2.0**2 == 4.0.
    assert car_race_collision(2.0) == 4.0


def test_r1_entrada_float_nao_inteira():
    assert car_race_collision(1.5) == pytest.approx(2.25)


def test_r1_entrada_none_levanta_type_error():
    # n**2 com None não é suportado: o código não trata esse caso.
    with pytest.raises(TypeError):
        car_race_collision(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        car_race_collision("3")
