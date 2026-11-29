import pytest
from alvo import count_up_to


# R1 — Retorna a lista dos primos estritamente menores que n (exemplos da docstring)

def test_r1_exemplo_n_5_retorna_2_3():
    assert count_up_to(5) == [2, 3]


def test_r1_exemplo_n_11_retorna_primos_ate_7():
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_exemplo_n_0_retorna_lista_vazia():
    assert count_up_to(0) == []


def test_r1_exemplo_n_20_retorna_primos_ate_19():
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_r1_exemplo_n_1_retorna_lista_vazia():
    assert count_up_to(1) == []


def test_r1_exemplo_n_18_retorna_primos_ate_17():
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


# R1 — Valores-limite do laço externo: range(2, n) (n = 0, 1, 2, 3)

def test_r1_limite_n_2_nao_inclui_2_pois_estritamente_menor():
    assert count_up_to(2) == []


def test_r1_limite_n_3_inclui_apenas_2():
    assert count_up_to(3) == [2]


def test_r1_limite_n_4_inclui_2_e_3():
    assert count_up_to(4) == [2, 3]


# R1 — Limite do primeiro primo (menor primo possível, i = 2 não entra no laço interno)

def test_r1_limite_menor_primo_2_e_detectado_sem_divisores_internos():
    assert count_up_to(3) == [2]


# R1 — Caminho em que o número é composto (is_prime = False com break)

def test_r1_composto_4_e_descartado():
    assert 4 not in count_up_to(5)
    assert count_up_to(5) == [2, 3]


def test_r1_composto_9_e_descartado():
    assert 9 not in count_up_to(10)
    assert count_up_to(10) == [2, 3, 5, 7]


def test_r1_quadrado_de_primo_25_e_descartado():
    assert 25 not in count_up_to(26)
    assert count_up_to(26) == [2, 3, 5, 7, 11, 13, 17, 19, 23]


# R1 — Limite do laço interno: divisor igual a i-1 e primos em fronteira de raiz quadrada

def test_r1_primo_49_nao_e_primo_divisivel_por_7():
    assert 49 not in count_up_to(50)


def test_r1_primo_97_e_incluido_no_limite_superior():
    resultado = count_up_to(98)
    assert resultado[-1] == 97


def test_r1_primo_no_limite_do_laco_interno_e_incluido():
    # 7 não é divisível por nenhum j em [2, 7), logo é primo
    assert 7 in count_up_to(8)


# R1 — Ordem e tipo do retorno

def test_r1_retorno_e_lista_ordenada_crescente():
    resultado = count_up_to(30)
    assert resultado == sorted(resultado)


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(count_up_to(10), list)


def test_r1_retorno_sem_duplicatas():
    resultado = count_up_to(100)
    assert len(resultado) == len(set(resultado))


# R1 — Entrada grande: contagem conhecida de primos menores que 100

def test_r1_quantidade_de_primos_menores_que_100_e_25():
    resultado = count_up_to(100)
    assert len(resultado) == 25
    assert resultado[-1] == 97


# R1 — Entradas inválidas (comportamento atual para negativos e não inteiros)

def test_r1_entrada_negativa_retorna_lista_vazia():
    assert count_up_to(-5) == []


def test_r1_entrada_negativa_zero_menos_um_retorna_lista_vazia():
    assert count_up_to(-1) == []


def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to(5.0)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to("10")
