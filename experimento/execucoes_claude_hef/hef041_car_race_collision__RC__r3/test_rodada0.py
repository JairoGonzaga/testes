import pytest

from alvo import car_race_collision


# ---------------------------------------------------------------------------
# R1 — Número de colisões é n**2 (cada um dos n carros da esquerda para a
# direita cruza cada um dos n carros da direita para a esquerda uma vez).
# ---------------------------------------------------------------------------


def test_r1_zero_carros_retorna_zero():
    # Valor-limite inferior: sem carros não há colisões.
    assert car_race_collision(0) == 0


def test_r1_um_carro_de_cada_lado_retorna_um():
    # Menor caso não trivial: um carro em cada direção colide uma vez.
    assert car_race_collision(1) == 1


def test_r1_dois_carros_por_lado_retorna_quatro():
    assert car_race_collision(2) == 4


def test_r1_tres_carros_por_lado_retorna_nove():
    assert car_race_collision(3) == 9


def test_r1_cinco_carros_por_lado_retorna_vinte_e_cinco():
    assert car_race_collision(5) == 25


def test_r1_dez_carros_por_lado_retorna_cem():
    assert car_race_collision(10) == 100


def test_r1_valor_grande_retorna_quadrado_exato():
    # Garante que não há truncamento/overflow artificial em valores maiores.
    n = 1000
    assert car_race_collision(n) == 1_000_000


def test_r1_resultado_e_inteiro():
    resultado = car_race_collision(4)
    assert isinstance(resultado, int)
    assert resultado == 16


def test_r1_sequencia_de_valores_pequenos_segue_quadrado():
    # Fixa o padrão n**2 em uma faixa de valores consecutivos.
    esperados = [0, 1, 4, 9, 16, 25, 36, 49]
    obtidos = [car_race_collision(n) for n in range(len(esperados))]
    assert obtidos == esperados


# ---------------------------------------------------------------------------
# R1 (entradas negativas) — O código não valida entrada: aplica n**2 diretamente.
# Para n negativo, n**2 é positivo. Estes testes fixam esse comportamento atual.
# ---------------------------------------------------------------------------


def test_r1_negativo_um_retorna_um():
    # Entrada inválida pela regra de negócio, mas o código atual devolve n**2.
    assert car_race_collision(-1) == 1


def test_r1_negativo_tres_retorna_nove():
    assert car_race_collision(-3) == 9


def test_r1_negativo_grande_retorna_quadrado_positivo():
    assert car_race_collision(-10) == 100


# ---------------------------------------------------------------------------
# R1 (tipos) — O código não valida tipo; fixa o comportamento para floats
# e booleanos, que são aceitos por ** em Python.
# ---------------------------------------------------------------------------


def test_r1_float_inteiro_retorna_float_quadrado():
    resultado = car_race_collision(2.0)
    assert resultado == 4.0
    assert isinstance(resultado, float)


def test_r1_float_fracionario_retorna_quadrado_fracionario():
    assert car_race_collision(1.5) == pytest.approx(2.25)


def test_r1_booleano_true_retorna_um():
    # bool é subclasse de int em Python; True**2 == 1.
    assert car_race_collision(True) == 1


def test_r1_booleano_false_retorna_zero():
    assert car_race_collision(False) == 0


# ---------------------------------------------------------------------------
# Entradas de tipo inválido — o código levanta TypeError, pois ** não aceita
# esses tipos com int/float. Fixa a exceção atual.
# ---------------------------------------------------------------------------


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        car_race_collision("3")


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        car_race_collision(None)


def test_r1_lista_levanta_type_error():
    with pytest.raises(TypeError):
        car_race_collision([2])
