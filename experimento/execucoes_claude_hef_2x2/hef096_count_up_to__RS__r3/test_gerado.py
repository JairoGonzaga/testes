import pytest
from alvo import count_up_to


# R1 — Retorna a lista dos números primos estritamente menores que n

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


# R1 — Valores-limite do laço externo: range(2, n)

def test_r1_limite_n_2_retorna_lista_vazia():
    # range(2, 2) é vazio: o menor valor de n que ainda não gera primos
    assert count_up_to(2) == []


def test_r1_limite_n_3_retorna_apenas_2():
    # 2 < 3 é o primeiro primo a entrar; 3 não entra (n é exclusivo)
    assert count_up_to(3) == [2]


def test_r1_limite_n_4_inclui_3_mas_nao_4():
    assert count_up_to(4) == [2, 3]


def test_r1_limite_n_exclusivo_primo_nao_incluido():
    # n é primo, mas o limite é exclusivo: n não aparece no resultado
    assert count_up_to(7) == [2, 3, 5]


def test_r1_limite_n_logo_apos_primo_inclui_primo():
    # n = p + 1 faz o primo p entrar no resultado
    assert count_up_to(8) == [2, 3, 5, 7]


# R1 — Ramo "is_prime = False" (composto detectado pelo laço interno)

def test_r1_composto_4_e_descartado():
    # 4 é divisível por 2: laço interno marca is_prime = False e faz break
    assert 4 not in count_up_to(10)


def test_r1_composto_9_e_descartado():
    # 9 é divisível por 3
    assert 9 not in count_up_to(10)


def test_r1_composto_com_multiplos_divisores_e_descartado():
    # 12 é divisível por 2, 3, 4 e 6; resultado para n=13 não contém 12
    assert count_up_to(13) == [2, 3, 5, 7, 11]


# R1 — Ramo "is_prime = True" (primo sem divisor no laço interno)

def test_r1_primo_2_e_aceito():
    # Para i = 2, range(2, 2) é vazio: is_prime permanece True
    assert 2 in count_up_to(3)


def test_r1_primo_3_e_aceito():
    # Para i = 3, range(2, 3) = [2]; 3 % 2 != 0, logo é primo
    assert 3 in count_up_to(4)


def test_r1_primo_grande_e_aceito():
    assert 97 in count_up_to(98)


# R1 — Ordem e tipo do retorno

def test_r1_retorno_e_lista():
    assert isinstance(count_up_to(10), list)


def test_r1_retorno_esta_em_ordem_crescente():
    resultado = count_up_to(50)
    assert resultado == sorted(resultado)


def test_r1_retorno_sem_duplicatas():
    resultado = count_up_to(50)
    assert len(resultado) == len(set(resultado))


def test_r1_retorno_e_nova_lista_a_cada_chamada():
    # Cada chamada cria a própria lista; mutar um resultado não afeta outro
    a = count_up_to(10)
    b = count_up_to(10)
    assert a == b
    assert a is not b


# R1 — Entradas de borda e inválidas (comportamento atual do código)

def test_r1_entrada_negativa_retorna_lista_vazia():
    # range(2, n) com n negativo é vazio, logo o código devolve []
    assert count_up_to(-1) == []


def test_r1_entrada_negativa_grande_retorna_lista_vazia():
    assert count_up_to(-100) == []


def test_r1_entrada_zero_retorna_lista_vazia():
    assert count_up_to(0) == []


def test_r1_entrada_float_inteira_levanta_typeerror():
    # range() não aceita float: o código atual levanta TypeError
    with pytest.raises(TypeError):
        count_up_to(5.0)


def test_r1_entrada_float_nao_inteira_levanta_typeerror():
    with pytest.raises(TypeError):
        count_up_to(5.5)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        count_up_to(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        count_up_to("10")


def test_r1_entrada_grande_retorna_primos_esperados():
    # Fixa o comportamento para um valor maior, sem depender de constantes externas
    resultado = count_up_to(30)
    assert resultado == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
