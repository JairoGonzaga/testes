import pytest

from alvo import even_odd_count


# R1 — Conta dígitos pares e ímpares (retorna tupla (pares, ímpares)).
# Exemplos da docstring


def test_r1_exemplo_negativo_docstring():
    # even_odd_count(-12) ==> (1, 1)
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    # even_odd_count(123) ==> (1, 2)
    assert even_odd_count(123) == (1, 2)


# R1 — Caminho do if (dígito par -> even_count += 1)


def test_r1_um_unico_digito_par_conta_como_par():
    assert even_odd_count(2) == (1, 0)


def test_r1_zero_e_digito_par():
    assert even_odd_count(0) == (1, 0)


def test_r1_apenas_digitos_pares_multiplos():
    assert even_odd_count(2468) == (4, 0)


# R1 — Caminho do else (dígito ímpar -> odd_count += 1)


def test_r1_um_unico_digito_impar_conta_como_impar():
    assert even_odd_count(1) == (0, 1)


def test_r1_apenas_digitos_impares_multiplos():
    assert even_odd_count(13579) == (0, 5)


# R1 — Laço sobre os dígitos: sem iterações (entrada sem dígitos após abs/str
# não ocorre com inteiros, mas o caso mínimo de um dígito cobre a 1ª iteração)
# e laço com várias iterações, misturando pares e ímpares.


def test_r1_mistura_pares_e_impares_mesma_contagem():
    assert even_odd_count(1234) == (2, 2)


def test_r1_mistura_com_mais_pares_que_impares():
    assert even_odd_count(2460) == (4, 0)


def test_r1_mistura_com_mais_impares_que_pares():
    assert even_odd_count(12345) == (2, 3)


# R1 — abs(num): sinal não altera a contagem (valores-limite do lado negativo)


def test_r1_negativo_de_um_digito_par():
    assert even_odd_count(-2) == (1, 0)


def test_r1_negativo_de_um_digito_impar():
    assert even_odd_count(-1) == (0, 1)


def test_r1_negativo_e_positivo_com_mesmos_digitos_contam_igual():
    assert even_odd_count(-987) == even_odd_count(987) == (1, 2)


def test_r1_menos_zero_equivale_a_zero():
    assert even_odd_count(-0) == (1, 0)


# R1 — Valores-limite de tamanho (um dígito vs. vários; número grande)


def test_r1_numero_com_zeros_internos():
    assert even_odd_count(1001) == (2, 2)


def test_r1_numero_grande_com_muitos_digitos():
    # 1234567890: pares 2,4,6,8,0 = 5; ímpares 1,3,5,7,9 = 5
    assert even_odd_count(1234567890) == (5, 5)


def test_r1_numero_grande_negativo():
    assert even_odd_count(-1234567890) == (5, 5)


def test_r1_repeticao_do_mesmo_digito():
    assert even_odd_count(777777) == (0, 6)
    assert even_odd_count(444444) == (6, 0)


# R1 — Retorno é sempre uma tupla de dois inteiros (ordem: pares, ímpares)


def test_r1_retorno_e_tupla_de_dois_elementos():
    resultado = even_odd_count(123)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)


def test_r1_ordem_do_retorno_pares_primeiro():
    # 2 é par, 1 é ímpar: deve retornar (1, 1) na ordem (pares, ímpares)
    assert even_odd_count(21) == (1, 1)
    assert even_odd_count(2) == (1, 0)
    assert even_odd_count(1) == (0, 1)


# R1 — Entradas inválidas: o código atual não valida o tipo; o comportamento
# fixado é o de levantar TypeError ao receber não-inteiros, pois abs(str) falha.




def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        even_odd_count("123")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        even_odd_count(None)
