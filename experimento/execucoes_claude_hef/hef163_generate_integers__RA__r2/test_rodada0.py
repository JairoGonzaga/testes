import pytest
from alvo import generate_integers


# R1: retorna os dígitos pares entre a e b (inclusive), em ordem crescente.

def test_r1_exemplo_ordem_crescente():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_argumentos_invertidos():
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_intervalo_sem_pares_validos():
    assert generate_integers(10, 14) == []


def test_r1_argumentos_iguais_par_no_intervalo():
    assert generate_integers(4, 4) == [4]


def test_r1_argumentos_iguais_impar():
    assert generate_integers(3, 3) == []


def test_r1_argumentos_iguais_acima_de_8():
    assert generate_integers(10, 10) == []


def test_r1_argumentos_iguais_abaixo_de_2():
    assert generate_integers(1, 1) == []


def test_r1_resultado_em_ordem_crescente_com_argumentos_invertidos():
    resultado = generate_integers(8, 4)
    assert resultado == sorted(resultado)
    assert resultado == [4, 6, 8]


# R1 - limite inferior: lower = max(2, min(a, b))

def test_r1_limite_inferior_a_menor_que_2_clampa_em_2():
    assert generate_integers(0, 4) == [2, 4]


def test_r1_limite_inferior_negativo_clampa_em_2():
    assert generate_integers(-5, 4) == [2, 4]


def test_r1_limite_inferior_exatamente_2_incluido():
    assert generate_integers(2, 2) == [2]


def test_r1_limite_inferior_1_clampa_em_2():
    assert generate_integers(1, 2) == [2]


def test_r1_limite_inferior_3_exclui_2():
    assert generate_integers(3, 4) == [4]


def test_r1_limite_inferior_a_maior_que_b_usa_menor_valor():
    assert generate_integers(5, 2) == [2, 4]


# R1 - limite superior: upper = min(8, max(a, b))

def test_r1_limite_superior_exatamente_8_incluido():
    assert generate_integers(8, 8) == [8]


def test_r1_limite_superior_9_clampa_em_8():
    assert generate_integers(2, 9) == [2, 4, 6, 8]


def test_r1_limite_superior_acima_de_8_clampa_em_8():
    assert generate_integers(6, 100) == [6, 8]


def test_r1_limite_superior_7_exclui_8():
    assert generate_integers(2, 7) == [2, 4, 6]


def test_r1_limite_superior_ambos_acima_de_8():
    assert generate_integers(9, 12) == []


def test_r1_limite_superior_b_maior_que_a_clampa():
    assert generate_integers(4, 50) == [4, 6, 8]


# R1 - paridade: i % 2 == 0

def test_r1_paridade_apenas_pares_no_intervalo_completo():
    assert generate_integers(1, 8) == [2, 4, 6, 8]


def test_r1_paridade_intervalo_so_impares_dentro_de_faixa_valida():
    assert generate_integers(3, 3) == []
    assert generate_integers(5, 5) == []
    assert generate_integers(7, 7) == []


def test_r1_paridade_par_unico_no_meio():
    assert generate_integers(4, 5) == [4]


def test_r1_paridade_impar_unico_no_meio():
    assert generate_integers(5, 5) == []


# R1 - entradas fora do domínio coberto pela docstring (intervalo vazio após clamp)

def test_r1_intervalo_totalmente_abaixo_de_2_retorna_lista_vazia():
    assert generate_integers(-10, 1) == []


def test_r1_intervalo_totalmente_acima_de_8_retorna_lista_vazia():
    assert generate_integers(9, 100) == []


def test_r1_entradas_zero_retorna_pares_validos():
    assert generate_integers(0, 0) == []
    assert generate_integers(0, 8) == [2, 4, 6, 8]


def test_r1_entradas_negativas_retorna_pares_validos():
    assert generate_integers(-4, -1) == []
    assert generate_integers(-4, 6) == [2, 4, 6]


# R1 - simetria de argumentos (min/max)

@pytest.mark.parametrize("a, b", [(2, 8), (8, 2), (1, 10), (10, 1), (4, 6), (6, 4)])
def test_r1_simetria_de_argumentos(a, b):
    assert generate_integers(a, b) == generate_integers(b, a)


# R1 - tipo do retorno

def test_r1_retorno_e_lista():
    assert isinstance(generate_integers(2, 8), list)


def test_r1_retorno_e_lista_vazia_quando_sem_pares():
    resultado = generate_integers(9, 9)
    assert isinstance(resultado, list)
    assert resultado == []


def test_r1_elementos_do_retorno_sao_inteiros():
    assert all(isinstance(x, int) for x in generate_integers(2, 8))


# R1 - entradas de tipos não numéricos: sem tratamento explícito no código,
# o comportamento atual é levantar exceção ao comparar/somar com int.

def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers(None, 8)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers("2", 8)
