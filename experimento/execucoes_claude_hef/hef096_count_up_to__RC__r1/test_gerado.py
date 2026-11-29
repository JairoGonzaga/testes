import pytest
from alvo import count_up_to


# R1 — Retorna os primos estritamente menores que n (exemplos da docstring)

def test_r1_exemplo_n5_retorna_2_3():
    assert count_up_to(5) == [2, 3]


def test_r1_exemplo_n11_retorna_primos_ate_7():
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_exemplo_n0_retorna_lista_vazia():
    assert count_up_to(0) == []


def test_r1_exemplo_n20_retorna_primos_ate_19():
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_r1_exemplo_n1_retorna_lista_vazia():
    assert count_up_to(1) == []


def test_r1_exemplo_n18_retorna_primos_ate_17():
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


# R1 — Valores-limite do laço externo: range(2, n)

def test_r1_limite_n2_retorna_lista_vazia_pois_2_nao_e_menor_que_2():
    assert count_up_to(2) == []


def test_r1_limite_n3_inclui_apenas_o_2():
    assert count_up_to(3) == [2]


def test_r1_limite_n4_inclui_2_e_3():
    assert count_up_to(4) == [2, 3]


def test_r1_limite_n_primo_exclui_o_proprio_n():
    # n=7 é primo, mas a especificação exige estritamente menor que n
    assert count_up_to(7) == [2, 3, 5]


def test_r1_limite_n_composto_logo_apos_primo():
    # n=8 : primos menores que 8
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_limite_n_negativo_retorna_lista_vazia():
    # range(2, n) com n negativo é vazio: comportamento atual
    assert count_up_to(-1) == []


def test_r1_limite_n_negativo_grande_retorna_lista_vazia():
    assert count_up_to(-100) == []


# R1 — Caminho do if is_prime False (divisor encontrado, break)

def test_r1_composto_4_e_descartado_por_divisor_2():
    assert 4 not in count_up_to(5)


def test_r1_composto_9_e_descartado_por_divisor_3():
    assert 9 not in count_up_to(10)
    assert count_up_to(10) == [2, 3, 5, 7]


def test_r1_composto_com_multiplos_divisores_e_descartado():
    # 15 = 3*5, 21 = 3*7 : compostos sem ser quadrados de primos
    resultado = count_up_to(25)
    assert 15 not in resultado
    assert 21 not in resultado


# R1 — Caminho do if is_prime True (append e continuidade do laço)

def test_r1_primo_sem_divisor_e_adicionado_no_fim():
    assert count_up_to(14)[-1] == 13


def test_r1_primos_saem_em_ordem_crescente():
    resultado = count_up_to(50)
    assert resultado == sorted(resultado)


def test_r1_primo_2_e_o_menor_caso_de_is_prime_true():
    # i=2: range(2,2) vazio, is_prime permanece True
    assert count_up_to(3) == [2]


def test_r1_primo_3_com_range_interno_de_um_elemento():
    # i=3: range(2,3) = [2], 3 % 2 != 0 -> primo
    assert count_up_to(4) == [2, 3]


# R1 — Valores grandes e consistência

def test_r1_n100_quantidade_de_primos_abaixo_de_100():
    resultado = count_up_to(100)
    assert len(resultado) == 25
    assert resultado[0] == 2
    assert resultado[-1] == 97


def test_r1_n1000_quantidade_de_primos_abaixo_de_1000():
    assert len(count_up_to(1000)) == 168


def test_r1_resultado_sempre_contem_apenas_primos():
    for p in count_up_to(60):
        assert p >= 2
        assert all(p % d != 0 for d in range(2, p))


def test_r1_resultado_e_lista_nova_a_cada_chamada():
    a = count_up_to(10)
    b = count_up_to(10)
    assert a == b
    assert a is not b


# R1 — Tipo de entrada

def test_r1_retorno_e_do_tipo_list():
    assert isinstance(count_up_to(10), list)


def test_r1_entrada_float_inteira_lanca_typeerror_no_range():
    with pytest.raises(TypeError):
        count_up_to(5.0)


def test_r1_entrada_string_lanca_typeerror():
    with pytest.raises(TypeError):
        count_up_to("10")


def test_r1_entrada_none_lanca_typeerror():
    with pytest.raises(TypeError):
        count_up_to(None)
