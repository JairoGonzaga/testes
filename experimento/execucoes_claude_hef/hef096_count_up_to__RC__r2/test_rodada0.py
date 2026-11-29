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


# R1 — Valores-limite do laço externo (range(2, n)) e da condição de primalidade

def test_r1_n_negativo_retorna_lista_vazia():
    # range(2, n) é vazio para n <= 2
    assert count_up_to(-1) == []


def test_r1_n_2_retorna_lista_vazia_pois_2_nao_e_menor_que_n():
    # limite inferior do range: 2 não entra quando n == 2
    assert count_up_to(2) == []


def test_r1_n_3_inclui_apenas_2():
    # menor n em que o primeiro primo (2) entra no resultado
    assert count_up_to(3) == [2]


def test_r1_n_4_inclui_2_e_3():
    assert count_up_to(4) == [2, 3]


def test_r1_n_5_exclui_o_proprio_limite():
    # 5 é primo, mas não é estritamente menor que n=5
    assert count_up_to(5) == [2, 3]


def test_r1_n_6_inclui_5_logo_abaixo_do_limite():
    assert count_up_to(6) == [2, 3, 5]


def test_r1_n_7_exclui_7_no_limite():
    assert count_up_to(7) == [2, 3, 5]


def test_r1_n_8_inclui_7_logo_abaixo_do_limite():
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_composto_4_nao_entra_na_lista():
    # 4 = 2*2: testa o caminho em que i % j == 0 marca is_prime = False
    assert 4 not in count_up_to(10)


def test_r1_quadrado_de_primo_9_nao_entra_na_lista():
    # 9 = 3*3: divisor encontrado em j == 3 (raiz do valor)
    assert 9 not in count_up_to(10)


def test_r1_primo_2_e_aceito_sem_divisores_no_laco_interno():
    # para i=2 o laço interno range(2, 2) é vazio, is_prime permanece True
    assert count_up_to(3) == [2]


def test_r1_primo_3_e_aceito_com_laco_interno_de_um_passo():
    # para i=3 o laço interno testa apenas j=2
    assert count_up_to(4) == [2, 3]


def test_r1_composto_com_divisor_no_fim_do_laco_interno_e_rejeitado():
    # 15 = 3*5 é rejeitado; 15 < 16 garante que está no intervalo
    result = count_up_to(16)
    assert 15 not in result
    assert result == [2, 3, 5, 7, 11, 13]


def test_r1_ordem_crescente_e_preservada():
    result = count_up_to(30)
    assert result == sorted(result)


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(count_up_to(10), list)


def test_r1_tipos_dos_elementos_sao_inteiros():
    assert all(isinstance(p, int) for p in count_up_to(20))


def test_r1_grande_n_100_retorna_25_primos():
    assert count_up_to(100) == [
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
        53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
    ]


def test_r1_chamadas_sucessivas_sao_independentes():
    # a lista 'primes' é criada a cada chamada; não há estado compartilhado
    first = count_up_to(10)
    second = count_up_to(10)
    assert first == second
    assert first is not second
