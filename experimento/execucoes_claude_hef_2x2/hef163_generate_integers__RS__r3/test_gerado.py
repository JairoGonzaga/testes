import pytest
from alvo import generate_integers


# R1 - Retorna os dígitos pares entre a e b (inclusive), em ordem crescente.

def test_r1_exemplo_docstring_ordem_crescente():
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_exemplo_docstring_ordem_invertida():
    assert generate_integers(8, 2) == [2, 4, 6, 8]


def test_r1_exemplo_docstring_sem_pares_no_intervalo():
    assert generate_integers(10, 14) == []


def test_r1_argumentos_iguais_par():
    assert generate_integers(4, 4) == [4]


def test_r1_argumentos_iguais_impar():
    assert generate_integers(5, 5) == []


def test_r1_intervalo_que_inclui_apenas_um_par():
    assert generate_integers(3, 4) == [4]


def test_r1_intervalo_comecando_em_impar_terminando_em_impar():
    assert generate_integers(3, 7) == [4, 6]


def test_r1_intervalo_de_um_digito_pares_inteiros():
    assert generate_integers(1, 8) == [2, 4, 6, 8]


def test_r1_intervalo_que_passa_do_limite_superior():
    assert generate_integers(2, 20) == [2, 4, 6, 8]


def test_r1_intervalo_totalmente_acima_de_8():
    assert generate_integers(9, 20) == []


def test_r1_intervalo_totalmente_abaixo_de_2():
    assert generate_integers(0, 1) == []


def test_r1_intervalo_totalmente_abaixo_de_2_negativos():
    assert generate_integers(-10, -1) == []


# R1 (valores-limite do lower = max(2, min(a, b)))

def test_r1_limite_inferior_min_igual_a_1():
    # min(a,b)=1 -> lower=2
    assert generate_integers(1, 2) == [2]


def test_r1_limite_inferior_min_igual_a_2():
    # min(a,b)=2 -> lower=2
    assert generate_integers(2, 2) == [2]


def test_r1_limite_inferior_min_igual_a_3():
    # min(a,b)=3 -> lower=3, 2 nao entra
    assert generate_integers(3, 3) == []


def test_r1_limite_inferior_min_igual_a_0_nao_inclui_zero():
    # min(a,b)=0 -> lower=2, zero nunca aparece
    assert generate_integers(0, 2) == [2]


def test_r1_limite_inferior_negativo_nao_inclui_negativos():
    assert generate_integers(-4, 4) == [2, 4]


# R1 (valores-limite do upper = min(8, max(a, b)))

def test_r1_limite_superior_max_igual_7():
    # max(a,b)=7 -> upper=7, 8 nao entra
    assert generate_integers(2, 7) == [2, 4, 6]


def test_r1_limite_superior_max_igual_8():
    # max(a,b)=8 -> upper=8, 8 entra
    assert generate_integers(2, 8) == [2, 4, 6, 8]


def test_r1_limite_superior_max_igual_9():
    # max(a,b)=9 -> upper=8, 8 entra e 9 nao
    assert generate_integers(2, 9) == [2, 4, 6, 8]


def test_r1_limite_superior_max_muito_grande():
    assert generate_integers(2, 1000) == [2, 4, 6, 8]


# R1 (ramo do if i % 2 == 0: ímpar excluído e par incluído)

def test_r1_filtro_par_exclui_impares_e_inclui_pares():
    assert generate_integers(2, 6) == [2, 4, 6]


def test_r1_filtro_par_apenas_impares_no_intervalo():
    assert generate_integers(3, 3) == []


# R1 (entradas simétricas: independência da ordem dos argumentos)

@pytest.mark.parametrize("a, b", [
    (2, 8), (3, 7), (1, 9), (2, 2), (5, 5), (10, 14), (0, 1), (-3, 6),
])
def test_r1_simetria_ordem_dos_argumentos(a, b):
    assert generate_integers(a, b) == generate_integers(b, a)


# R1 (entradas de tipos não inteiros: comportamento atual)

def test_r1_entrada_float_levanta_typeerror_no_range():
    with pytest.raises(TypeError):
        generate_integers(2.0, 8)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers(None, 8)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        generate_integers("2", "8")
