import pytest
from alvo import count_up_to


# ---------------------------------------------------------------------------
# R1 — Retorna a lista dos números primos estritamente menores que n
# ---------------------------------------------------------------------------

def test_r1_exemplo_n5_retorna_2_3():
    # Exemplo da docstring: count_up_to(5) => [2,3]
    assert count_up_to(5) == [2, 3]


def test_r1_exemplo_n11_retorna_primos_ate_7():
    # Exemplo da docstring: count_up_to(11) => [2,3,5,7]
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_exemplo_n0_retorna_lista_vazia():
    # Exemplo da docstring: count_up_to(0) => []
    assert count_up_to(0) == []


def test_r1_exemplo_n20_retorna_primos_ate_19():
    # Exemplo da docstring: count_up_to(20) => [2,3,5,7,11,13,17,19]
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_r1_exemplo_n1_retorna_lista_vazia():
    # Exemplo da docstring: count_up_to(1) => []
    assert count_up_to(1) == []


def test_r1_exemplo_n18_retorna_primos_ate_17():
    # Exemplo da docstring: count_up_to(18) => [2,3,5,7,11,13,17]
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


# ---------------------------------------------------------------------------
# R1 — Valores-limite do laço externo: range(2, n)
# ---------------------------------------------------------------------------

def test_r1_limite_n2_retorna_lista_vazia():
    # range(2, 2) é vazio: n=2 não inclui o próprio 2 (estritamente menor que n)
    assert count_up_to(2) == []


def test_r1_limite_n3_inclui_somente_2():
    # Primeiro valor em que 2 entra no resultado
    assert count_up_to(3) == [2]


def test_r1_limite_n4_inclui_2_e_3():
    assert count_up_to(4) == [2, 3]


def test_r1_limite_n_primo_nao_inclui_o_proprio_n():
    # n primo (7) não aparece no resultado: exclusão estrita
    assert count_up_to(7) == [2, 3, 5]


def test_r1_limite_n_composto_logo_apos_primo():
    # n=8 inclui 7 (menor que 8) mas não 8
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_limite_n_primo_11_exclui_11():
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_limite_n_composto_12_inclui_11():
    assert count_up_to(12) == [2, 3, 5, 7, 11]


# ---------------------------------------------------------------------------
# R1 — Caminho do laço interno e condição `i % j == 0` (detecção de não primos)
# ---------------------------------------------------------------------------

def test_r1_caminho_is_prime_false_por_divisor_2():
    # 4 é divisível por 2 -> is_prime = False
    assert 4 not in count_up_to(5)


def test_r1_caminho_is_prime_false_por_divisor_3():
    # 9 é divisível por 3 -> is_prime = False
    assert 9 not in count_up_to(10)


def test_r1_caminho_is_prime_true_sem_divisores():
    # 7 não tem divisores em range(2, 7) -> is_prime permanece True
    assert 7 in count_up_to(8)


def test_r1_caminho_quadrado_de_primo_nao_e_primo():
    # 25 = 5*5 é composto
    result = count_up_to(26)
    assert 25 not in result
    assert 23 in result


def test_r1_caminho_composto_com_divisor_no_limite_superior():
    # 6 é composto (divisível por 2 e 3)
    assert 6 not in count_up_to(7)


def test_r1_caminho_break_nao_afeta_resultado_de_primos():
    # Números primos grandes devem ser incluídos mesmo com laço interno completo
    assert count_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


# ---------------------------------------------------------------------------
# R1 — Ordem e tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(count_up_to(10), list)


def test_r1_retorno_ordenado_crescente():
    result = count_up_to(50)
    assert result == sorted(result)


def test_r1_retorno_elementos_sao_inteiros():
    assert all(isinstance(p, int) for p in count_up_to(30))


def test_r1_retorno_nova_lista_a_cada_chamada():
    a = count_up_to(10)
    b = count_up_to(10)
    assert a == b
    assert a is not b


# ---------------------------------------------------------------------------
# R1 — Entradas maiores (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_entrada_100_quantidade_de_primos():
    # Existem 25 primos abaixo de 100
    assert len(count_up_to(100)) == 25


def test_r1_entrada_100_ultimo_primo_97():
    assert count_up_to(100)[-1] == 97


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora do domínio (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_retorna_lista_vazia():
    # range(2, -5) é vazio: o código atual não levanta erro para negativos
    assert count_up_to(-5) == []


def test_r1_entrada_negativa_menos_um_retorna_lista_vazia():
    assert count_up_to(-1) == []


def test_r1_entrada_float_levanta_type_error():
    # range() não aceita float: comportamento atual é TypeError
    with pytest.raises(TypeError):
        count_up_to(5.5)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to("10")
