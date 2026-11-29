import pytest

from alvo import count_up_to


# R1 — Retorna a lista dos primeiros primos estritamente menores que n.

def test_r1_exemplo_n_5_retorna_2_3():
    # R1: exemplo da docstring
    assert count_up_to(5) == [2, 3]


def test_r1_exemplo_n_11_retorna_primos_ate_7():
    # R1: exemplo da docstring
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_exemplo_n_20_retorna_primos_ate_19():
    # R1: exemplo da docstring
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_r1_exemplo_n_18_exclui_o_proprio_n_quando_nao_primo():
    # R1: exemplo da docstring (resultado não inclui 19 pois 19 > 18)
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


def test_r1_n_zero_retorna_lista_vazia():
    # R1: exemplo da docstring — valor-limite inferior
    assert count_up_to(0) == []


def test_r1_n_um_retorna_lista_vazia():
    # R1: exemplo da docstring — valor-limite (1 não é primo e nada é < 1 e primo)
    assert count_up_to(1) == []


def test_r1_n_dois_retorna_lista_vazia_pois_nenhum_primo_e_menor_que_2():
    # R1: fronteira — o menor primo é 2, que não é estritamente menor que 2
    assert count_up_to(2) == []


def test_r1_n_tres_inclui_apenas_2():
    # R1: fronteira — 2 < 3 e é primo; 3 não é estritamente menor que 3
    assert count_up_to(3) == [2]


def test_r1_n_primo_nao_e_incluido_no_resultado():
    # R1: "menores que n" — o próprio n primo não entra na lista
    resultado = count_up_to(7)
    assert 7 not in resultado
    assert resultado == [2, 3, 5]


def test_r1_n_composto_logo_apos_primo_inclui_o_primo_anterior():
    # R1: "menores que n" — n = 4 deve incluir 2 e 3
    assert count_up_to(4) == [2, 3]


def test_r1_resultado_contem_apenas_primos_em_ordem_crescente():
    # R1: a lista é formada pelos primos, em ordem crescente
    resultado = count_up_to(30)
    assert resultado == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert resultado == sorted(resultado)
    assert len(set(resultado)) == len(resultado)


def test_r1_resultado_e_uma_lista():
    # R1: o retorno é um array (lista)
    assert isinstance(count_up_to(10), list)


def test_r1_n_grande_retorna_primos_corretos_sem_incluir_n():
    # R1: verificação de valor maior, com o último elemento sendo o maior primo < n
    resultado = count_up_to(100)
    assert resultado[-1] == 97
    assert all(x < 100 for x in resultado)
    assert len(resultado) == 25
