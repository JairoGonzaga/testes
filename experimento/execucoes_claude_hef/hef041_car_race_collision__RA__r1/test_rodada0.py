import pytest

from alvo import car_race_collision


# R1: o número de colisões é n**2 (cada um dos n carros da esquerda
# para a direita colide com cada um dos n carros da direita para a esquerda).


def test_r1_zero_carros_retorna_zero():
    assert car_race_collision(0) == 0


def test_r1_um_carro_por_lado_retorna_um():
    assert car_race_collision(1) == 1


def test_r1_dois_carros_por_lado_retorna_quatro():
    assert car_race_collision(2) == 4


def test_r1_tres_carros_por_lado_retorna_nove():
    assert car_race_collision(3) == 9


def test_r1_quatro_carros_por_lado_retorna_dezesseis():
    assert car_race_collision(4) == 16


def test_r1_cinco_carros_por_lado_retorna_vinte_e_cinco():
    assert car_race_collision(5) == 25


def test_r1_dez_carros_por_lado_retorna_cem():
    assert car_race_collision(10) == 100


def test_r1_valor_grande_retorna_quadrado_exato():
    assert car_race_collision(1000) == 1_000_000


def test_r1_valor_muito_grande_mantem_precisao_inteira():
    n = 10**6
    assert car_race_collision(n) == n * n


def test_r1_resultado_cresce_quadraticamente_entre_limites_vizinhos():
    # Valores-limite vizinhos ao zero: n=0 -> 0, n=1 -> 1, n=2 -> 4
    assert car_race_collision(1) - car_race_collision(0) == 1
    assert car_race_collision(2) - car_race_collision(1) == 3


def test_r1_retorno_e_inteiro():
    resultado = car_race_collision(7)
    assert isinstance(resultado, int)
    assert resultado == 49


def test_r1_quadrado_perfeito_para_sequencia_de_entradas():
    for n in range(0, 21):
        assert car_race_collision(n) == n**2


def test_r1_simetria_numero_de_colisoes_independe_do_sentido():
    # A função recebe um único n que representa os dois conjuntos (mesmo tamanho).
    # Verifica que o resultado é o produto n * n, ou seja, o mesmo para ambos os lados.
    for n in (3, 7, 12):
        assert car_race_collision(n) == n * n


# Entradas inválidas: o código atual não faz validação explícita. Ele apenas
# calcula n**2 para qualquer objeto que suporte **. Fixa-se esse comportamento.


def test_r1_entrada_negativa_retorna_quadrado_positivo():
    # Comportamento atual: não há validação; (-3)**2 == 9.
    assert car_race_collision(-3) == 9


def test_r1_entrada_negativa_um_retorna_um():
    assert car_race_collision(-1) == 1


def test_r1_entrada_float_inteira_retorna_float():
    # Comportamento atual: 2.0**2 == 4.0 (float).
    resultado = car_race_collision(2.0)
    assert resultado == 4.0
    assert isinstance(resultado, float)


def test_r1_entrada_float_fracionaria_retorna_float():
    assert car_race_collision(1.5) == pytest.approx(2.25)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        car_race_collision(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        car_race_collision("3")
