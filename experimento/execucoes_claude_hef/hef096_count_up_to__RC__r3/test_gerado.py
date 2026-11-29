import pytest

from alvo import count_up_to


# R1 — Retorna a lista dos primos estritamente menores que n (exemplos da docstring)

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

def test_r1_limite_n2_retorna_lista_vazia():
    # range(2, 2) é vazio: 2 não é estritamente menor que 2
    assert count_up_to(2) == []


def test_r1_limite_n3_inclui_apenas_2():
    # range(2, 3) = [2]; 3 não entra por ser igual a n
    assert count_up_to(3) == [2]


def test_r1_limite_n4_inclui_2_e_3():
    assert count_up_to(4) == [2, 3]


def test_r1_n_igual_primo_nao_e_incluido():
    # 7 é primo, mas não é menor que 7
    assert count_up_to(7) == [2, 3, 5]


def test_r1_n_igual_primo_mais_um_inclui_primo_anterior():
    # 8 > 7, portanto 7 entra
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_n_igual_composto_nao_altera_resultado():
    # 9 não é primo; resultado é o mesmo de n=8
    assert count_up_to(9) == [2, 3, 5, 7]


def test_r1_n_igual_composto_10():
    assert count_up_to(10) == [2, 3, 5, 7]


# R1 — Caminho do laço interno: divisor encontrado (is_prime = False, break)

def test_r1_composto_par_4_e_excluido():
    # 4 % 2 == 0 -> não primo
    assert 4 not in count_up_to(10)


def test_r1_composto_quadrado_9_e_excluido():
    # 9 % 3 == 0 -> não primo
    assert 9 not in count_up_to(10)


def test_r1_composto_produto_de_primos_15_e_excluido():
    assert 15 not in count_up_to(16)


def test_r1_composto_quadrado_de_primo_25_e_excluido():
    assert 25 not in count_up_to(26)


# R1 — Caminho do laço interno: nenhum divisor (is_prime permanece True)

def test_r1_primo_2_e_incluido_sem_iteracao_interna():
    # range(2, 2) vazio: 2 é adicionado
    assert 2 in count_up_to(3)


def test_r1_primo_3_e_incluido():
    # range(2, 3) = [2]; 3 % 2 != 0 -> primo
    assert 3 in count_up_to(4)


def test_r1_primo_grande_97_e_incluido():
    assert 97 in count_up_to(98)


def test_r1_primo_grande_97_ausente_quando_n_igual_97():
    assert 97 not in count_up_to(97)


# R1 — Ordem e tipo do retorno

def test_r1_retorno_e_lista():
    assert isinstance(count_up_to(10), list)


def test_r1_retorno_ordenado_crescente():
    resultado = count_up_to(50)
    assert resultado == sorted(resultado)


def test_r1_retorno_sem_duplicatas():
    resultado = count_up_to(50)
    assert len(resultado) == len(set(resultado))


def test_r1_resultado_para_n_50():
    assert count_up_to(50) == [
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47
    ]


def test_r1_chamadas_independentes_nao_compartilham_estado():
    primeiro = count_up_to(10)
    primeiro.append(999)
    segundo = count_up_to(10)
    assert 999 not in segundo
    assert segundo == [2, 3, 5, 7]


# R1 — Entradas fora do domínio (não-negativo): comportamento atual do código

def test_r1_entrada_negativa_retorna_lista_vazia():
    # range(2, -5) é vazio; o código não lança erro
    assert count_up_to(-5) == []


def test_r1_entrada_negativa_menos_um_retorna_lista_vazia():
    assert count_up_to(-1) == []


def test_r1_entrada_float_com_range_levanta_typeerror():
    # range não aceita float: comportamento atual é TypeError
    with pytest.raises(TypeError):
        count_up_to(5.0)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_up_to(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        count_up_to("10")
